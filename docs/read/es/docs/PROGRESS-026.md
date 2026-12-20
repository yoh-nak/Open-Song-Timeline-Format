<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-026.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 2501–2600

<a id="linuxで他のosのサイドチェインを再生する"></a>
## Reproducir en Linux proyectos de cadena lateral de otros sistemas

Volver a abrir en el anfitrión CLAP de Linux los OSTFP guardados en macOS y Windows. Adjuntar al informe el registro de verificación de ambas frecuencias.

GitHub Actions reprodujo los OSTFP de macOS y Windows a 44,1 y 48 kHz. Los ocho cambios y el PCM coincidieron en cada reproducción. [Registro de reproducción en Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48020390160/job/147321845126)

<a id="サイドチェイン曲線を3つのosで照合する"></a>
## Comparar curvas de cadena lateral en tres sistemas operativos

La comprobación de distribución compara los cambios guardados y el PCM de salida a 48 kHz y 44,1 kHz.

El PCM coincidió byte por byte a ambas frecuencias en Linux, macOS y Windows. Al volver a abrir en Windows los OSTFP guardados en Linux y macOS, también coincidieron los cambios de parámetros y el PCM. [Comparación en GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48018063449/job/147313874188)

<a id="保存済みサイドチェインの再生証跡を持ち運ぶ"></a>
## Hacer portátiles las pruebas de reproducción de la cadena lateral

Registra el OSTFP, los cambios por fotograma y el PCM de salida para verificarlos en un nuevo proceso CLAP.

<a id="441-khzの素材配置とサイドチェイン曲線を同時に照合する"></a>
## Verificar la colocación nativa y las curvas guardadas a 44,1 kHz

Interpola un detector que empieza entre fotogramas y reprodúcelo con el umbral y la relación guardados en ambos SDK.

<a id="pythonとtypescriptで保存済みのサイドチェイン曲線を照合する"></a>
## Cotejar curvas de cadena lateral guardadas con Python y TypeScript

Vuelve a abrir el mismo OSTFP con ambos SDK y compara valores nativos, posiciones de fotograma y resultados de procesos CLAP separados.

<a id="保存済みのサイドチェイン曲線をclapで再生する"></a>
## Reproducir curvas de cadena lateral guardadas mediante CLAP

Convierte los Source Ticks de umbral y relación del OSTFP en fotogramas y compara el audio CLAP con C++ directo.

<a id="全フレームのサイドチェイン変更を分割して照合する"></a>
## Verificar la automatización de todos los fotogramas al dividir el bloque

Cambia el umbral y la relación en cada fotograma y coteja el bloque de ocho fotogramas y la división en 3, 1 y 4 con la curva directa de C++.

<a id="しきい値とレシオの同時変更をフレーム単位で照合する"></a>
## Comprobar los cambios simultáneos de umbral y relación en el mismo fotograma

Compara los dos eventos CLAP en el mismo fotograma con la curva directa de C++ y mide el tiempo de procesamiento.

<a id="短いブロックでもサイドチェインを比較する"></a>
## Comparar el procesamiento de la cadena lateral con bloques cortos

Permite elegir la frecuencia y el tamaño de bloque y compara los resultados de CLAP y C++ a 44,1 kHz con bloques de 64 fotogramas.

<a id="clap経由とc直接呼び出しのサイドチェインを測る"></a>
## Medir el procesamiento de la cadena lateral en CLAP y C++ directo

Comprueba ambos resultados con las mismas señales y compara el tiempo de procesamiento por bloque.

<a id="python-apiのサンプルリンクを再生成する"></a>
## Regenerar el enlace al ejemplo de la API de Python

Actualiza el enlace a la conversión de Source Tick del ejemplo de mezcla y corrige la comparación de la referencia que falló en la CI de distribución.

<a id="単体zipからportable-dspを組み込む手順を検証する"></a>
## Verificar la integración de Portable DSP desde el ZIP de código independiente

Extrae el ZIP de código, ejecuta sus pruebas de C++ y comprueba los ejemplos con la biblioteca instalada y el host CLAP de referencia opcional. [Compilación y pruebas independientes](../sdk/portable-dsp/README.md#build-and-run)

<a id="準備済みportable-dsp処理のヒープ使用を実測する"></a>
## Medir el uso de memoria dinámica durante el procesamiento preparado de Portable DSP

Mide las asignaciones y liberaciones de C++ durante las llamadas de procesamiento de la prueba independiente. [Compilación y pruebas independientes](../sdk/portable-dsp/README.md#build-and-run)

<a id="mcpのwav照合失敗の原因を識別する"></a>
## Identificar los motivos de fallo de la verificación WAV por MCP

Devuelve a las aplicaciones externas un motivo legible por máquinas cuando el WAV o el informe no supera la verificación. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="mcpで複数の書き出し結果を選んで照合する"></a>
## Seleccionar y verificar varias exportaciones mediante MCP

Permite que el cliente elija por un identificador uno de los pares de WAV e informe registrados al inicio. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="mcpから指定済みのwavと計測レポートを照合する"></a>
## Cotejar un WAV y su informe de medición a través de MCP

Usa una herramienta MCP de solo lectura para verificar los dos archivos que el operador elige al inicio. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="外部アプリからwav照合の入出力を照会する"></a>
## Consultar entradas y resultados de la verificación WAV desde una aplicación externa

Publica el orden de los argumentos y los esquemas JSON de entrada y salida antes de abrir los archivos. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="wavと計測レポートのコピーを照合する"></a>
## Cotejar una copia del WAV con su informe de medición

Comprueba el WAV y vuelve a contar los fotogramas PCM dentro y fuera de los intervalos del informe sin abrir el proyecto de origen. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="pcmの計測結果をwavのバイト列に紐付ける"></a>
## Vincular la medición de PCM con los bytes del WAV

Registra el SHA-256 y el tamaño antes de publicar el WAV terminado para poder cotejar una copia con el informe de medición. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="経路の到達可能区間と実際のpcmを照合する"></a>
## Comparar el PCM medido con los intervalos en los que puede llegar señal

Une los intervalos solapados de la ruta seleccionada y cuenta los fotogramas PCM exportados que contienen señal dentro y fuera de esos intervalos. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="wavを書きながらpcmピークと無音フレームを測る"></a>
## Medir picos PCM y fotogramas silenciosos al exportar el WAV

El PCM cuantizado exportado proporciona los picos por canal, el recuento de fotogramas con todos los canales en cero y los límites de señal no nula. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="経路ごとにクリップの信号が届き得る区間を確認する"></a>
## Consultar los intervalos de contribución por ruta

La escucha combina la colocación de clips, el silencio a lo largo de la ruta y la activación de envíos para mostrar cuándo puede llegar la señal al punto seleccionado. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="試聴前にミュートとセンド無効の区間を確認する"></a>
## Consultar silencio y envíos desactivados antes de escuchar

Los intervalos de silencio de pista, bus y máster y los de envíos desactivados pueden consultarse por separado en la misma cuadrícula que los clips. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="事前検証でクリップの配置とwavの読み取り範囲を確認する"></a>
## Consultar la colocación y la lectura del WAV antes de exportar

El informe muestra por pista dónde se colocan los clips, qué fotogramas del WAV se leen, la posición fraccionaria y los intervalos sin cobertura antes de mezclar. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="書き出す区間とミックスを事前に検証する"></a>
## Validar el intervalo y la mezcla antes de exportar

La preparación coincide con la escucha e informa en JSON de los fotogramas previstos y los dispositivos de ganancia inicializados. Comprueba los recortes PCM y las rutas antes de exportar el WAV. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="試聴前に保存済みのミキサー経路を確認する"></a>
## Consultar las rutas guardadas antes de la escucha

La inspección lee como JSON los destinos, envíos, pistas de ganancia y rutas seleccionables hacia el máster. Los clips y las posiciones de muestras se comprueban en la exportación. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="production-sessionのミックスをライブラリなしで書き出す"></a>
## Exportar la mezcla de una Production Session sin biblioteca

Cuando las rutas seleccionadas no tienen dispositivos, la escucha exporta un WAV con los ajustes de clip y mezclador guardados sin cargar una biblioteca Portable DSP. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="デバイスのないトラックをミックスに加える"></a>
## Incluir una pista sin dispositivos en la mezcla

La escucha aplica los niveles de clip guardados, los fundidos, el fader y las rutas. Puede combinarse con pistas que usan dispositivos a la frecuencia del WAV original. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="マスターでトラックの直接出力とバス出力を合わせる"></a>
## Sumar las salidas de pista y de bus en el máster

Selecciona la ruta directa guardada al máster y suma la señal posfader de la pista con las salidas de bus. La suma pasa por el dispositivo y fader del máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="合算したバス出力にマスターの保存済みデバイスを適用する"></a>
## Aplicar un dispositivo máster a las salidas de bus sumadas

Suma las señales que llegan al máster, aplica el dispositivo de ganancia Portable DSP guardado y después el fader, balance y silencio. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="子バスの出力を親バスで受けて試聴する"></a>
## Escuchar un bus hijo a través del padre

La escucha sigue las salidas guardadas y suma la salida del bus hijo con la entrada local del padre. El dispositivo y fader del padre procesan la suma antes del máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="複数のバスを一つのマスターで試聴する"></a>
## Escuchar varios buses en un máster

Cada bus aplica su dispositivo y fader guardados. Las señales se alinean y suman antes de aplicar los controles de máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="選んだバスをマスター出力で試聴する"></a>
## Escuchar el bus seleccionado en la salida máster

La escucha sigue la salida directa del bus y exporta un WAV aplicando el nivel, balance estéreo y silencio del máster. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="バスで直接出力とセンドを合算する"></a>
## Sumar las salidas directas y los envíos en el bus

La escucha comprueba el destino de salida directa guardado y combina la señal posfader con los envíos en la misma entrada de bus. Las dos rutas de una pista usan un solo procesador de ganancia. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="センドの合算に保存済みバスデバイスを適用する"></a>
## Aplicar el dispositivo de bus guardado a la suma de envíos

La escucha suma los envíos al mismo bus en coma flotante y aplica la ganancia Portable DSP guardada. El WAV puede capturar la señal antes o después del fader del bus. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="合算したセンドをバスのフェーダー後で試聴する"></a>
## Escuchar los envíos sumados después del fader del bus

Se puede aplicar la automatización guardada de nivel, balance estéreo y silencio a la suma de envíos. En Windows se comprobaron 4.275 fotogramas a través de un cambio de tempo y se confirmó que la entrada del bus seguía siendo audible con el bus silenciado. [Instrucciones de escucha](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="複数トラックのセンドを同じバス入力で合わせる"></a>
## Combinar envíos de varias pistas en una entrada de bus

Se alinearon dos pistas con dispositivos de ganancia independientes en los fotogramas del Score y se sumaron antes de convertir a PCM24. Un cálculo independiente comprobó 4275 fotogramas, incluida la reproducción de la segunda pista a través del límite de un bloque de procesamiento.

<a id="同じバスに入るトラックのセンドを合算する"></a>
## Sumar los envíos de una pista hacia el mismo bus

Se sumaron los envíos prefader y posfader en la misma entrada de bus, con contribución cero del envío desactivado. Un cálculo independiente cubrió 375 fotogramas durante el cambio de tempo. La selección de 225 fotogramas coincidió con la exportación completa dentro de una unidad PCM24.

<a id="保存済みセンドをバスの入力で試聴する"></a>
## Escuchar un envío guardado en la entrada del bus

Se exportó la señal que entra en el bus usando la toma prefader o posfader y la ganancia guardada del envío. Se comprobaron el silencio de origen, la activación y la ganancia del envío durante un cambio de tempo. La salida directa coincidió con la del proyecto sin envíos.

<a id="トラックの音量パンミュートのオートメーションを試聴する"></a>
## Escuchar la automatización de ganancia, panoramización y silencio

Se compararon ambas tomas con un cálculo independiente en 375 fotogramas que incluyen un cambio de tempo. La toma posfader siguió la ganancia, la panoramización y el silencio guardados, y la toma prefader conservó la salida del dispositivo en el mismo intervalo.

<a id="保存済みのフェーダー音量とパンを反映して試聴する"></a>
## Escuchar el fader y la panoramización guardados

Se aplicaron el fader y la panoramización guardados después del dispositivo de pista. Las muestras que superan el límite PCM en la etapa prefader se mantienen en coma flotante hasta exportar el WAV.

<a id="同じオーディオトラックのクリップを重ねて試聴する"></a>
## Escuchar varios clips juntos en una pista de audio

Se sumaron en coma flotante los clips nativos antes de aplicar la ganancia del dispositivo y exportar a PCM24. Se compararon los 2250 fotogramas, incluidos el solapamiento y un hueco de 375 fotogramas, con un cálculo independiente. La selección de 750 fotogramas coincidió con la sección correspondiente de la renderización completa.

<a id="ネイティブクリップを先に来る終点まで書き出す"></a>
## Exportar el clip nativo hasta su primer extremo

Se exportaron 696 fotogramas cuando la línea de tiempo terminó antes y 750 cuando el recorte terminó primero. Ambos se comprobaron mediante un cálculo independiente. Una selección que cruzaba el límite de la fuente se detuvo en el mismo fotograma.

<a id="録音クリップの区間書き出しで元のフェードを維持する"></a>
## Conservar los fundidos al exportar parte de un clip

Los fundidos guardados se aplicaron antes del dispositivo a partir de los Ticks del clip original. Un cálculo independiente cubrió los 375 fotogramas que incluyen el cambio de tempo. La exportación parcial de 225 fotogramas empezó y terminó dentro de los fundidos y coincidió con el mismo intervalo de la renderización completa.

<a id="録音クリップのゲインをデバイスの前に適用する"></a>
## Aplicar la ganancia del clip antes del dispositivo de pista

Se aplicaron los +6,02 dB guardados del clip antes del dispositivo de pista. Las muestras fuera del rango PCM se mantuvieron en coma flotante hasta la conversión a WAV. La selección de 225 fotogramas coincidió con la sección correspondiente de la renderización completa.

<a id="録音クリップの一部をtickで指定して書き出す"></a>
## Exportar una parte de un clip grabado por Tick

Se exportaron 225 fotogramas que abarcan un cambio de tempo y 86 fotogramas que terminan en el límite del clip. Ambos resultados coincidieron con las secciones correspondientes del WAV procesado completo.

<a id="録音クリップのゲインをテンポ変更の前後で照合する"></a>
## Verificar la ganancia de un clip grabado al cambiar el tempo

Se verificaron los dos canales de 375 fotogramas de un clip grabado que pasa de 112 BPM a 140 BPM. Se calculó la ganancia de forma independiente a partir de los Ticks del Score. La diferencia máxima fue de 0,5 unidades PCM.

<a id="小数フレームに置いた録音クリップを試聴する"></a>
## Escuchar una grabación colocada en un fotograma fraccionario

La salida comienza en el fotograma 429 de la canción e interpola la grabación 3/7 de fotograma después del inicio del recorte. Al final mantiene la última muestra del recorte y evalúa la ganancia en la misma línea de tiempo.

<a id="録音クリップに保存済みゲインを適用する"></a>
## Aplicar la ganancia guardada a un clip grabado

El ejemplo recortó 750 fotogramas de una grabación del OSTFP y aplicó la ganancia guardada de la pista a la que pertenece el clip. Programó el cambio según la posición del clip en la canción y usó por separado el desplazamiento en el WAV original.

<a id="保存済みゲインの処理前後を同じ演奏で測る"></a>
## Medir la misma interpretación antes y después de aplicar la ganancia guardada

Se midieron los picos y el RMS de la misma pista principal de 90 000 fotogramas antes y después de aplicar su curva de ganancia. El gráfico de ventanas de 6000 fotogramas indica las posiciones del Score y de los eventos usados en el procesamiento.

<a id="保存済みゲインを対象トラックの試聴に適用する"></a>
## Aplicar la ganancia guardada a la pista seleccionada

El ejemplo aplica la curva de ganancia guardada en el OSTFP solo a la pista que contiene el dispositivo. También renderiza el mismo fragmento en seco y muestra el plan de ganancia sin crear un WAV.

<a id="ゲイン計画の処理前後を音声と実測図で比較する"></a>
## El acorde estéreo de un segundo muestra los pasos y las rampas en dos WAV y una comparación de picos y RMS medidos. Distintos tamaños de bloque producen la misma comparación. Las rampas interrumpidas no muestran la marca de objetivo alcanzado.

Comparar el antes y el después de un plan de ganancia con audio y mediciones

<a id="保存済みゲイン計画を単体ツールでwavに適用する"></a>
## Aplicar un plan de ganancia guardado a un WAV con la herramienta independiente

La herramienta independiente aplicó pasos y rampas por trama de entrada a WAV PCM16 y PCM24. También guardó como WAV el plan de 268 tramas de un OSTFP sin leer el OSTFP original.

<a id="線形ゲインの途中から始める試聴を照合する"></a>
## El fragmento de Source Tick 3 a 9 empieza en la trama absoluta 1125/7. La ganancia inicial y los valores tras el cambio de tempo se compararon con un cálculo independiente desde ese origen fraccionario a lo largo de 268 tramas. Redondear el origen primero dio valores distintos.

Comparar una audición que comienza en medio de una rampa de ganancia

<a id="テンポ変更をまたぐ線形ゲインをportable-dspで再生する"></a>
## El anfitrión divide la interpolación por Source Tick en los cambios de tempo y puntos de automatización y la convierte en rampas por trama de audio. En Windows se compararon 514 tramas estéreo con un cálculo independiente. El error máximo por muestra fue de aproximadamente 3,0×10⁻⁸ y la salida coincidió con tres tamaños de bloque.

Reproducir una rampa de ganancia lineal a través de un cambio de tempo con Portable DSP

<a id="保存済みのゲインレーンをportable-dspの処理に渡す"></a>
## El documento Production y el grafo DSP de OSTFP dan una ganancia inicial de 0,25 y cambios en las tramas 54 y 375. En Windows, el procesador de ganancia independiente en C produjo las mismas 482 tramas estéreo con tres tamaños de bloque.

Aplicar una pista de ganancia guardada con Portable DSP

<a id="フレーム途中から始まる抜粋のカットオフ位置を照合する"></a>
## Comparar los cortes cuando un fragmento empieza entre tramas

Al restar el inicio de 5/8 de trama antes de redondear, los cortes quedan en las tramas 0, 2 y 8. El resultado coincide con un WAV procesado en esas posiciones explícitas y difiere del WAV obtenido al redondear primero las posiciones absolutas.

<a id="カットオフ変更を音声フレームへ丸める境界を確認する"></a>
## Comprobar los cambios de corte en los límites de redondeo

Las posiciones 2,5 y 7,5 se redondean a las tramas pares 2 y 8. Si distintos Source Ticks caen en la misma trama o un cambio se redondea al final del WAV, el cliente informa de la posición y rechaza la exportación antes de renderizar.

<a id="試聴wavの保存先が処理中に競合しても先着ファイルを保持する"></a>
## La prueba crea otro WAV en el destino después del filtrado y justo antes de publicar la salida. La exportación informa del fallo, conserva el primer WAV byte por byte y elimina los archivos temporales.

Conservar el primer WAV publicado si hay un conflicto al exportar una audición

<a id="ローパスのカットオフ変更への対応を試聴前に確認する"></a>
## Consultar el soporte de planes de cortes antes de renderizar la audición

Una biblioteca Portable DSP anterior rechaza la exportación filtrada y su descripción antes de renderizar si se piden cambios del corte. Con esa misma biblioteca se puede guardar una audición WAV normal sin aplicar el paso bajo.

<a id="スコアで指定したローパス処理をwavに保存する"></a>
## Guardar en WAV una audición con el paso bajo programado en la partitura

El mismo plan de medición permite guardar la audición filtrada en un WAV PCM16 o PCM24 nuevo. El cliente puede describir el plan antes de renderizar y protege cualquier WAV que exista en el destino.

<a id="テンポ変更を挟むカットオフの適用位置を照合する"></a>
## La audición ajusta el corte del paso bajo en tres posiciones en torno a un cambio de 120 a 90 BPM. Las mediciones del plan en ticks coinciden con las del plan en tramas de audio en 90 ventanas. Retrasar cada ajuste una trama cambia el RMS cerca del cambio de tempo.

Comparar la posición de los cortes alrededor de un cambio de tempo

<a id="スコア上のカットオフ変更を試聴の計測図に重ねる"></a>
## Mostrar los cambios de corte de la partitura en el gráfico de audición

El mapa de tempo convierte los cambios de corte de Source Tick a tramas de audio del fragmento. El gráfico comparativo de picos y RMS muestra que la entrada en 6/8 y el corte coinciden en la misma trama.

<a id="wavのカットオフ変更前後を実測して図にする"></a>
## Dibujar el efecto medido de los cambios de corte de un WAV

En Windows, bloques de 257 y 4096 tramas para el mismo WAV estéreo produjeron el mismo gráfico de pico y RMS. El tono de 200 Hz conserva casi su nivel inicial, mientras que el de 8 kHz se atenúa al bajar el corte.

<a id="wavのカットオフ変更をjsonでまとめて指定する"></a>
## Programar cambios de corte de WAV en JSON

Los cambios siguen el orden de las tramas de entrada. El historial del filtro continúa con tres cambios en un bloque y la CLI y MCP local producen el mismo WAV.

<a id="wavの指定フレームでローパスのカットオフを変更する"></a>
## Cambiar el corte del filtro paso bajo en una trama WAV

La CLI y MCP local produjeron el mismo WAV con distintos tamaños de bloque al cambiar el corte. Un cambio en el límite final o después de la entrada no publica el destino.

<a id="cとpythonの単体アプリからローパスのカットオフを変更する"></a>
## Cambiar el corte del filtro paso bajo desde aplicaciones C y Python

La función opcional de la ABI 1 de C conserva el historial del filtro al cambiar el corte. Las bibliotecas anteriores siguen admitiendo el filtrado con corte fijo.

<a id="リージョンのゲイン変換を含むサイドチェーン試験を照合する"></a>
## Comparar muestras de sidechain con ganancia interpolada de región

Las versiones de Node.js y Python de la CI de distribución reproducen la diferencia al aplicar la ganancia de una región ajustada antes del FIR. La prueba aplica la tolerancia existente a la conversión de dB a amplitud y conserva la comparación exacta de los resúmenes, los bytes guardados y deshacer.

<a id="cのローパスで履歴を保ったままカットオフを変更する"></a>
## Cambiar el corte de un filtro paso bajo en C++ conservando el historial

La misma instancia cambió de 12 kHz a 6 kHz en un límite de muestra. La respuesta anterior continuó tras el cambio y la salida entrelazada coincidió con la planar.

<a id="拍子変更後の試聴を波形svgで表示する"></a>
## Dibujar la forma de onda SVG tras un cambio de compás

El inspector WAV actual midió el audio estéreo en 13 ventanas. El SVG tiene dos paneles de canal y marca el 6/8 en la trama 0 y el límite del fragmento en la trama 308 571.

<a id="拍子変更後に作曲した4小節をportable-dspで試聴する"></a>
## El renderizado directo del Core y el renderizado local por MCP desde OSTFP produjeron el mismo WAV estéreo PCM24 de 308 571 tramas a 48 kHz. El compás de 6/8 empieza en el marcador de la trama 0.

Escuchar con Portable DSP cuatro compases generados tras un cambio de compás

<a id="44のイントロに続く68の4小節を作曲する"></a>
## Componer cuatro compases de 6/8 tras una introducción en 4/4

Ambos SDK generaron acordes, melodía, bajo y batería para cuatro compases de 6/8 desde el Source Tick 1920. Los resultados en Core y OSTFP coincidieron y conservaron los compases del resto de la canción, la nota inicial, las rutas de mezcla de OSTFP y el adjunto.

<a id="拍子が変わる曲の同じ小節に3パートを生成する"></a>
## Generar tres partes en un compás de una canción con cambios de compás

Tras una introducción en 4/4, dos notas de melodía, dos de bajo y ocho golpes de batería se alinean en el Source Tick 1920 de un compás de 6/8. El mapa de compases se conserva al guardar y reabrir Core y OSTFP. Los generadores rechazan un inicio fuera de la cuadrícula o un cambio dentro del compás.

<a id="拍子が変わる曲の中でharmonyを4小節生成する"></a>
## Generar cuatro compases de Harmony en una canción con cambios de compás

Harmony acepta cuatro compases completos en un mismo compás compatible aunque la canción cambie antes o después. El ejemplo de 6/8 después de una introducción en 4/4 verifica cuatro acordes y comprueba que el acorde inicial y los cambios de compás se conservan al reabrir Core y OSTFP.

<a id="ostf-toolsのsqliteチェックポイントを証跡から再検証する"></a>
## Verificar los puntos de control SQLite de OSTF Tools desde los archivos conservados

La referencia SQLite conserva la base cerrada y comprueba la revisión, los bytes del proyecto guardado y la conservación del segundo proyecto. Linux y macOS verifican sus archivos antes de publicarlos. Otro trabajo de Linux también comprueba ambos.

<a id="ostf-toolsの標準入出力試験をsqliteの保存処理につなぐ"></a>
## Conectar las pruebas de OSTF Tools por entrada y salida estándar a SQLite

El anfitrión de referencia de Python puede usar SQLite por la vía de entrada y salida estándar. La vista previa lee la revisión y los bytes guardados. Al aplicar o deshacer solo se reemplaza el punto de control en la revisión esperada. La exportación final Core u OSTFP se compara con el anfitrión de JavaScript.

<a id="標準入出力の編集試験で古いundoによる上書きを防ぐ"></a>
## Impedir que un Deshacer obsoleto sobrescriba un cambio más nuevo en la prueba portable

La prueba portable guarda otro cambio tras guardar y reabrir la edición original. Comprueba que un Deshacer obsoleto conserva el proyecto más reciente y el recuento de Deshacer en Core y OSTFP. El artefacto de CI de Linux del adaptador externo volvió a verificar los 52 casos previos en Windows.

<a id="外部ホストでもostf-toolsの標準入出力試験を実行する"></a>
## Ejecutar las pruebas de OSTF Tools por entrada y salida estándar con un anfitrión externo

Un adaptador externo puede invocar la herramienta de prueba por entrada y salida estándar. El verificador ejecuta el anfitrión de referencia independiente de Python como adaptador externo y lo compara con JavaScript. El artefacto anterior de Linux pasó la comprobación de huella y la revisión sin conexión de 52 casos en Windows.

<a id="ostf-toolsの編集試験をlinuxとmacosのciに追加する"></a>
## Añadir pruebas de OSTF Tools en Linux y macOS a la CI

Los anfitriones de referencia JavaScript y Python usan entrada y salida estándar para comprobar la cancelación de vistas previas, la aplicación, el guardado, la reapertura y Deshacer. Un trabajo independiente en Linux vuelve a comprobar la evidencia conservada por Linux y macOS sin iniciar los anfitriones.

<a id="ostf-toolsのプレビューから適用と再読込までを照合する"></a>
## Comprobar OSTF Tools desde la vista previa hasta aplicar y reabrir

Se registran el candidato, el estado guardado y la profundidad de Deshacer antes de aplicar. Se compara la edición de la vista previa con la partitura guardada y reabierta. Una sola acción de Deshacer debe restaurar el estado original en Core y OSTFP.

<a id="ostf-toolsのプレビューを取り消しても保存状態が変わらないことを確認する"></a>
## Verificar que cancelar la vista previa de OSTF Tools conserva el proyecto guardado

Los casos opcionales de vista previa comparan el candidato válido, el proyecto persistido durante la vista previa y la exportación tras cancelar, y comprueban que el recuento de Deshacer se mantiene. Los archivos conservados permiten repetir la verificación sin conexión.

<a id="ostf-toolsの編集要求と提案を元のスコアから照合する"></a>
## Comprobar las solicitudes y propuestas de OSTF Tools con la partitura original

Los controles en vivo y sin conexión comprueban las solicitudes y propuestas esperadas a partir de la partitura original, la selección y el caso. Detectan errores idénticos de ambos anfitriones aunque coincidan las huellas del informe.

<a id="ostf-toolsの編集プロファイル試験を保存後に再検証する"></a>
## Volver a verificar el perfil de edición de OSTF Tools desde archivos guardados

La prueba con dos anfitriones puede conservar las solicitudes y propuestas reales, los proyectos guardados, las partituras reabiertas y las exportaciones finales tras Deshacer. Los archivos y el informe permiten comprobar la edición y el estado final sin reiniciar los anfitriones.

<a id="nativeリージョンの波形を途中から読み出す"></a>
## Leer la forma de onda de una región nativa desde una posición de búsqueda

La prueba lee 110 cuadros PCM16 estéreo reales con un Plan a 48 kHz y un WAV a 44,1 kHz. Compara una lectura continua con bloques fuera de orden y comprueba el silencio tras el final del recorte y la reanudación en la Visit repetida.

<a id="planの出力フレームからnativeリージョンの素材位置を求める"></a>
## Obtener la posición del audio nativo desde cuadros de salida del Plan

Las regiones nativas también aceptan las fracciones exactas de Source Tick del Plan. Ambos SDK incluyen pruebas de cambios de tempo, repetición de Visit y final del recorte, con salida a 48 kHz y un recurso a 44,1 kHz.

<a id="planの正確なsource-tickをfitリージョンへ渡す"></a>
## Pasar Source Ticks exactos del Plan a regiones fit

La fracción del Plan pasa directamente al cálculo de cuadros de origen de la región fit sin conversión a coma flotante. Ambas pruebas comparan una fracción derivada de un BPM decimal y 110 lecturas de audio que incluyen una repetición. La referencia de la API documenta el formato y el límite de precisión.

<a id="小数bpmとvisitの保存順を検証する"></a>
## Verificar BPM decimal y el orden guardado de Visit

La prueba compara dos Scores con valores de BPM 96.100000000000001 y 96.1 y confirma que los fotogramas de salida se corresponden con fracciones exactas distintas. Invertir la lista JSON de Visit conserva el resultado si los ordinales se mantienen. JavaScript y Python en Windows verifican un OSTFP sin documento Production.

<a id="有限planの出力フレームから元のsource-tickを取得する"></a>
## Leer los Source Ticks originales de los fotogramas de salida de un Plan finito

La nueva API convierte la posición de una muestra de salida en el Source Tick original fraccionario de un Plan finito con cambios de tempo y saltos de Visit. A 48 kHz, el fotograma 55 justo después de la repetición corresponde al Source Tick 1/75. JavaScript y Python en Windows verificaron los límites y la lectura de origen de 110 fotogramas.

<a id="小数のsource-tickをまとめて素材フレームに変換する"></a>
## Convertir Source Ticks fraccionarios en fotogramas de origen por lotes

Lea en un solo lote las posiciones de origen de una región fit combinando Source Ticks enteros y fraccionarios. La API resuelve la región una sola vez y devuelve fracciones reducidas en el orden de entrada. JavaScript y Python en Windows verificaron fracciones equivalentes, el rechazo por rango o presupuesto y las posiciones leídas para 110 fotogramas de salida.

<a id="fitリージョンの素材フレーム位置を分数で取得する"></a>
## Leer las posiciones de origen de regiones fit como fracciones

La API lee sin redondear el fotograma de origen de un Source Tick. Con 62 fotogramas desde el fotograma 5 ajustados a 3 Ticks, la posición un Tick después del inicio es 77/3. JavaScript y Python en Windows verificaron ambas políticas de tono, los límites de la región, el modo de reproducción no compatible y los diagnósticos de búsqueda y límite de trabajo.

<a id="重なったaudio-regionの片方だけをミュートする"></a>
## Silenciar una de dos regiones de audio superpuestas

La prueba superpone regiones nativa y fit en la misma pista que alimenta el detector y silencia solo la región fit. La región nativa sigue alimentando al detector y el FIR compartido conserva la muestra anterior de fit durante un fotograma. JavaScript y Python en Windows compararon 110 fotogramas estéreo y verificaron la repetición, el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="検出経路のfit-audio-regionでゲインを保持する"></a>
## Conservar la ganancia de una región fit en la ruta del detector

Los hosts de referencia asignan cada posición original del tema al intervalo de audio elegido en una región ajustada a la duración de la canción. Aplican ganancia lineal con followRate, donde el tono sigue la velocidad de reproducción. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y comprobaron el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="検出ポートへ直結するaudio-regionの線形ゲインを検証する"></a>
## Verificar la ganancia lineal de una región conectada directamente al detector

Los hosts calculan la ganancia de la región para cada fotograma a partir de la posición original y la aplican a la entrada del FIR. Aplicar la misma ganancia después del efecto da una señal diferente. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y verificaron la repetición, el final de la región, el borrado de la selección de Visit de otra pista, el guardado y la acción de deshacer.

<a id="検出経路にある通常audio-regionのオートメーションを保持する"></a>
## Conservar la automatización de regiones de audio ordinarias en la ruta del detector

Al cambiar la selección de Visit de otra pista, la ganancia y el silencio de una región de audio ajena al Comp siguen aplicándose al mismo audio y en los mismos Source Ticks. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y verificaron la repetición, el final de la región, el guardado y la acción de deshacer.

<a id="sendの有効化と送信元のミュートが同時に起きる場合を検証する"></a>
## Verificar la activación simultánea del envío y el silencio de su origen

Cuando un envío se activa en el mismo Source Tick en que se silencia su origen, no aporta señal al bus detector hasta que se levanta el silencio. Las otras entradas permanecen. JavaScript y Python en Windows compararon 110 fotogramas a 48 kHz y comprobaron el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="連続したvisit内でミュートが効くフレームを照合する"></a>
## Comprobar en qué fotogramas se aplica el silencio dentro de una Visit continua

La prueba compara un punto de silencio dentro de un segmento continuo a 48 kHz con entradas directas al detector y por bus. El silencio empieza en el fotograma 24, numerado desde cero, se levanta en el 55 al comenzar la repetición y vuelve en el 79. JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el guardado y la acción de deshacer.

<a id="検出経路のaudio-trackミュートをvisit編集で保持する"></a>
## Conservar el silencio de una pista de audio de la ruta detectora al editar una Visit

Al entrar en vigor el silencio escalonado en una pista de audio, la salida ordinaria y el envío dejan de aportar al bus detector. Una conexión directa sigue su política de silencio. JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el borrado de la selección de Visit, el guardado y la acción de deshacer.

<a id="上流busのミュートと別トラックの検出信号を照合する"></a>
## Comprobar el silencio del bus anterior y una señal de detección independiente

Aunque el bus detector ignore su propio silencio para la clave, silenciar el bus anterior solo detiene esa ruta. Se conserva la señal de la pista independiente y la señal del bus anterior vuelve al inicio de la repetición. JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el guardado y la acción de deshacer.

<a id="検出用busのミュートをvisit編集で保持する"></a>
## Conservar el silencio del bus detector al editar una Visit

El silencio escalonado se evalúa en la posición original de la canción. La salida del bus sigue el silencio y la señal de detección se detiene cuando `followMute: true` está activado. Al repetir el intervalo se vuelve a evaluar el valor guardado en su inicio. Los hosts de referencia JavaScript y Python en Windows compararon 110 fotogramas y comprobaron el guardado y la acción de deshacer.

<a id="ステレオトラックからモノラルbusへの経路をvisit編集で保持する"></a>
## Conservar una pista estéreo conectada a un bus mono al editar una Visit

Se dirigieron una pista estéreo y otra mono a un bus detector mono. Los hosts JavaScript y Python en Windows cotejaron 110 fotogramas del mismo OSTFP por promedio de canales y mezcla descendente de potencia constante. Guardar y deshacer preservaron los canales y la ruta. Se rechazó una conexión estéreo directa al puerto detector mono.
