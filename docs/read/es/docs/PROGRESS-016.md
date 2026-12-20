<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-016.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-016.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-016.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-016.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 1501–1600

<a id="ゲイン処理でクリップした件数を出力wavの端点件数と比較する"></a>
## Comparar recortes por ganancia y extremos del WAV de salida

Desde `d373ee51`, las cuatro guías encadenan análisis, ganancia y nuevo análisis por MCP. Hay una muestra en un extremo de entrada, tres de salida y dos recortes durante el proceso. La muestra 16.384 llega exactamente a 32.767. El cliente MCP Windows y los ejemplos cotejaron PCM, recuentos y conservación del original. [Analizar antes y después de la ganancia](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

El CI Ubuntu de `ff87d287` superó la secuencia. Quedaba comparar muestras simultáneas izquierda y derecha en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Las referencias del producto escalar normalizado para señales idénticas, opuestas, ortogonales, un lado silencioso y rangos vacíos están en `artifacts/wav-stereo-similarity-reference-03yu1ryl/reference.json`. Los dos últimos casos dan `null` porque el cociente no está definido. Faltaba IA externa. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47291002192/job/144899122343)

<a id="wavでpcm16の端点に達したサンプルを数える"></a>
## Contar muestras WAV en los extremos PCM16

Desde `61f24589`, `--include-pcm16-limits` añade recuentos al análisis. JSON y MCP admiten `includePcm16Limits` y devuelven `pcm16Limits` por canal de −32.768 y 32.767. El recuento cubre el rango seleccionado independientemente de las ventanas de pico. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

Windows cotejó 4.103 fotogramas, nueve desde 4.094 y un rango vacío con entrada intacta. Pasaron dos CTest, MCP, JSON de las cuatro guías y generación. Quedaban Ubuntu y una prueba de ganancia en `test_wav_gain_mcp.py` para mostrar por separado extremos y muestras recortadas. Faltaba IA externa. La publicación seguía en pausa.

<a id="極性反転からモノラル化へつなぐ"></a>
## Conectar inversión de polaridad y mezcla mono

Desde `8c5f0d2c`, MCP invierte solo la derecha de tres fotogramas estéreo iguales y mezcla a mono. Windows dio PCM `[0, -1, 0]` y pico `1/32768` con entrada intacta. En el fotograma saturado, la media −0,5 se redondea a −1. Las cuatro guías incorporan el orden y ejemplo; pasó la generación. [Comprobar cancelación tras la inversión](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

El CI Ubuntu de `33c14294` superó la secuencia. Quedaba contar extremos PCM16 por canal en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Un extremo no permite deducir si hubo recorte anterior. Los recuentos para 4.103 fotogramas, nueve desde 4.094 y el rango vacío están en `artifacts/wav-pcm16-limits-reference-m39z52eb/reference.json`. Faltaba IA externa. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47286721622/job/144885049691)

<a id="ローカルjsonとmcpでwavの極性を反転する"></a>
## Invertir polaridad WAV por JSON y MCP

Desde `d8692fe2`, JSON añade `describe_polarity` e `invertPolarity`, y MCP `portable_dsp_wav_invert_polarity`. Permite elegir canal y devuelve otro WAV y el número de saturaciones. Pasaron dos CTest Windows y MCP. Los cuatro ejemplos JSON invirtieron solo la derecha y contaron una saturación. Pasó el CI nativo Ubuntu. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [CI nativo Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47285682626/job/144881692759)

Quedaba comprobar el adaptador en Ubuntu y combinar inversión unilateral y mezcla mono en `test_wav_gain_mcp.py` para verificar cancelación y límites PCM16. Faltaba IA externa. La publicación seguía en pausa.

<a id="独立cliでwavの極性を反転する"></a>
## Invertir la polaridad de WAV desde la CLI

Desde `7ced3a55`, `--invert-polarity` y `--describe-polarity` crean otro WAV con PCM16 negado en todos los canales mono o estéreo, o en un lado. Al negar −32.768 se satura a 32.767 y se contabiliza. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Windows cotejó 4.103 fotogramas a izquierda, derecha y ambos canales y los recuentos 821, 821 y 1.642. Pasaron dos CTest con mono, vacío y rechazo de sobrescritura, además de MCP y las cuatro guías. Quedaban Ubuntu y conectar `--describe-polarity` a JSON/MCP. La publicación seguía en pausa.

<a id="mcpで無音追加後に元の音声を取り出す"></a>
## Recuperar el audio original tras añadir silencio con MCP

Desde `2c46aa2c`, las guías transfieren el nombre y los datos de fotogramas devueltos por el relleno a la extracción. Windows reprodujo los cuatro ejemplos y cotejó PCM y formato. MCP recuperó cuatro fotogramas desde el 2 en un WAV de siete. [Encadenar relleno y extracción](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

El CI Ubuntu de `187165a1` superó la secuencia MCP. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284807292/job/144878797329)

Quedaba invertir la polaridad PCM16 en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`. Las referencias de 4.103 fotogramas para izquierda, derecha y ambas, y el recuento de saturación al negar −32.768, están en `artifacts/wav-polarity-reference-f21fd9yh/reference.json`.

<a id="ローカルjsonとmcpでwavに無音を追加する"></a>
## Añadir silencio a WAV por JSON y MCP

Desde `5f9eb8ea`, JSON ofrece `describe_padding` y `padSilence`, y MCP ofrece `portable_dsp_wav_pad_silence`. Windows comprobó ambos rellenos, entrada vacía, límites RIFF y rechazo de sobrescritura. Extraer desde la posición y longitud devueltas recuperó el PCM exacto. Las cuatro guías incluyen llamadas y conservan el diagrama. [Añadir silencio a un WAV](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

El CI Ubuntu de `2c46aa2c` superó CTest y MCP stdio. Los cuatro ejemplos de Windows coincidieron con 12.308 fotogramas de referencia. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284416370/job/144877538426)

<a id="独立cliでwavの先頭と末尾に無音を追加する"></a>
## Añadir silencio a los extremos de WAV desde la CLI

Desde `0f612f51`, `--pad-silence` y `--describe-padding` añaden la cantidad indicada antes y después de PCM16 mono o estéreo y copian el PCM intacto. Se genera otro WAV tras revisar los límites de cabecera. Se devuelven ambos rellenos y la longitud original. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

Windows añadió 7 fotogramas antes y 4.100 después de 8.201. El PCM de 12.308 fotogramas coincidió con `903a4761000afbf72b544e8047d7416ca49d2c53b189e4119a7ccec823c167ec`. Referencia: `artifacts/wav-padding-reference-swmsc4pf/reference.json`. Pasaron dos CTest, MCP y comandos de las guías, y Ubuntu independiente para `3c64d514`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47283029222/job/144872977689)

<a id="ローカルjsonとmcpでpcm16-wavを逆再生用に書き出す"></a>
## Invertir WAV PCM16 por JSON local y MCP

Desde `b51f034a`, JSON ofrece `describe_reverse` y `reverse`, y MCP `portable_dsp_wav_reverse`. Dos inversiones recuperaron los bytes exactos de WAV mono, estéreo y vacío en Windows. Se rechazaron rutas externas y sobrescritura. Las cuatro guías añaden JSON y conservan el diagrama. [Invertir un WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

El CI Ubuntu de `0f612f51` superó CTest y MCP stdio. Los cuatro ejemplos Windows coincidieron con la referencia de 8.201 fotogramas. Faltaba probar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47282603822/job/144871574900)

<a id="独立cliでpcm16-wavを逆再生用に書き出す"></a>
## Invertir en el tiempo un WAV PCM16 desde la CLI

Desde `30a598d9`, `--reverse` y `--describe-reverse` leen bloques desde el final e invierten los fotogramas de cada bloque. El nuevo WAV conserva las muestras, el orden de los canales, la frecuencia y el total de fotogramas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Windows invirtió 8.201 fotogramas estéreo y cotejó el SHA-256 PCM `effc17f239e4e95c8a17753480303e0a59566de21f1bc2b6fffae01044ac49b8`. Referencia: `artifacts/wav-reverse-reference-k8hwg55f/reference.json`. Pasaron dos CTest, MCP y las cuatro guías. Ubuntu independiente pasó para `8c8047e3`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281968339/job/144869478126)

<a id="ローカルjsonとmcpでpcm16-wavを再生順につなぐ"></a>
## Concatenar WAV PCM16 por JSON y MCP

Desde `9a6ed3f7`, JSON añade `describe_concatenation` y `concatenate`, y MCP `portable_dsp_wav_concatenate`. CTest y stdio Windows comprobaron encadenar una extracción, ambos órdenes, el límite por fotogramas y entrada vacía. Las cuatro guías conservan el diagrama y añaden JSON. [Concatenar WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another)

El CI Ubuntu de `30a598d9` superó CTest y MCP stdio. Los cuatro ejemplos JSON en Windows coincidieron con 4.103 fotogramas de referencia. Faltaba verificar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281558455/job/144868152828)

<a id="独立cliでpcm16-wavを再生順につなぐ"></a>
## Concatenar WAV PCM16 en orden de reproducción desde la CLI

Desde `c039d600`, `--concatenate` y `--describe-concatenation` concatenan WAV del mismo número de canales y frecuencia en el orden dado. Copian el PCM íntegro de ambas entradas. El recuento de la primera indica el punto de unión. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Windows unió 4.097 y 6 fotogramas y cotejó los 4.103 con la identidad PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`. Pasaron dos CTest, MCP y comandos de las guías. Referencia: `artifacts/wav-concat-reference-j8w_94tu/reference.json`. Ubuntu independiente pasó para `8e437fc3`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280566756/job/144864865893)

<a id="mcpでステレオwavを左右に分けて再結合する"></a>
## Separar y reunir un WAV estéreo mediante MCP

Desde `7e06c87b`, las cuatro guías separan el estéreo y construyen la unión con los nombres de canales y archivos devueltos. Windows ejecutó cada guía y comprobó igualdad de PCM y formato. El cliente MCP confirmó que invertir el orden intercambia izquierda y derecha. [Reproducir la separación y unión](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

El CI Ubuntu de `c039d600` superó MCP. Para repetir, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba verificar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280167336/job/144863541310)

<a id="ローカルjsonとmcpでモノラルwav-2本をステレオに組み立てる"></a>
## Unir dos WAV mono en estéreo mediante JSON y MCP

Desde `d33374d0`, JSON añade `describe_stereo_join` y `joinStereo`, y MCP `portable_dsp_wav_join_stereo`. CTest y MCP stdio en Windows verificaron que ambas entradas quedan en la carpeta y se rechazan discrepancias y sobrescrituras. Separar y reunir restauró el PCM original. Las cuatro guías incluyen llamadas y conservan el diagrama. [Unir dos WAV mono](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

El CI Ubuntu de `f946352b` superó CTest y MCP stdio. Windows ejecutó los cuatro ejemplos JSON. Una prueba aparte separó y reunió 4.103 fotogramas y coincidió con la referencia. Informe: `artifacts/wav-stereo-join-reference-oc47vdrm/round-trip-qbbqdmqx/report.json`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279567967/job/144861562380)

<a id="独立cliでモノラルwav-2本をステレオに組み立てる"></a>
## Unir dos WAV mono en estéreo desde la CLI

Desde `245a1b80`, `--join-stereo` y `--describe-stereo-join` toman dos WAV PCM16 mono con igual frecuencia y número de fotogramas. En el archivo nuevo, el primero aporta la izquierda y el segundo la derecha. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Windows cotejó 4.103 fotogramas con la identidad PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`. Se probaron diferencias de frecuencia y longitud, límites RIFF y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías, además de Ubuntu `portable-dsp-standalone` para `d33374d0`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279204269/job/144860367378)

<a id="ローカルjsonとmcpでステレオwavの片側を取り出す"></a>
## Exportar un canal estéreo por JSON local y MCP

Desde `9ce5bdb1`, JSON añade `describe_channel_selection` y `selectChannel` y MCP añade `portable_dsp_wav_select_channel`. CTest y stdio Windows cotejaron PCM izquierdo y derecho, canal, pico y rechazo de una selección inválida. Las cuatro guías conservan los diagramas e incluyen las llamadas JSON. [Exportar un solo canal](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Ubuntu CI de `e2940919` superó CTest y stdio. En Windows el JSON de las cuatro guías coincidió con el PCM de referencia. Faltaba verificar un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47278283334/job/144857301509)

La referencia intercalada de 4.103 fotogramas coincidió con el estéreo original. Las entradas con tasa o longitud distinta están en `artifacts/wav-stereo-join-reference-oc47vdrm/`. Quedaba implementar la unión en `sdk/portable-dsp/examples/standalone/wav_gain.cpp` y cotejar el SHA-256 de `reference.json`.

<a id="独立cliでステレオwavの片側を取り出す"></a>
## Exportar un canal WAV estéreo desde la CLI

Desde `39c26a52`, `--select-channel` y `--describe-channel-selection` copian PCM16 izquierdo o derecho a un WAV mono. El resultado identifica el canal y el pico de salida. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Windows cotejó 4.103 fotogramas de cada lado byte a byte. Pasaron dos CTest, MCP y las cuatro guías. Ubuntu `portable-dsp-standalone` pasó para `9ce5bdb1`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277957826/job/144856239489)

<a id="mcpでトリム後にフェードをかけて元の位置を記録する"></a>
## Fundir un recorte con MCP y conservar su posición de origen

Desde `20358b32`, las cuatro guías pasan el recorte al fundido y guardan el inicio original en el cliente. En Windows, los ejemplos coincidieron con cinco fotogramas PCM, del 2 al 6 de la fuente. MCP también rechazó un fundido más largo que el clip. [Reproducir la secuencia](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

Ubuntu CI de `594079b4` superó la secuencia MCP. Una prueba JSON separada está en `artifacts/trim-fade-reference-z_jw0ngg/report.json`. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba verificar un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277316857/job/144854116456)

Se extrajo PCM de izquierda y derecha de un estéreo de 4.103 fotogramas. Los SHA-256 y muestras en el límite están en `artifacts/wav-channel-reference-2dk1_0mj/reference.json`. Quedaba añadir la selección de canal en `sdk/portable-dsp/examples/standalone/wav_gain.cpp`.

<a id="ローカルjsonとmcpでwavの先頭と末尾を切り詰める"></a>
## Recortar extremos de WAV por JSON local y MCP

Desde `89659873`, JSON añade `describe_trim` y `trim` y MCP añade `portable_dsp_wav_trim`. Se devuelven nombre, inicio en el original y ambos recuentos. Windows coincidió con el PCM y rechazó sobrescritura. El cliente MCP midió un WAV vacío, con pico y RMS cero en ambos canales. Los diagramas vigentes siguen mostrando el umbral y la selección en las cuatro guías. [Recortar extremos de WAV](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Ubuntu CI de `20358b32` superó CTest y MCP stdio. Windows ejecutó el JSON de las cuatro guías y cotejó el PCM de referencia. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276885711/job/144852689992)

<a id="独立cliでwavの先頭と末尾を切り詰める"></a>
## Recortar los extremos silenciosos de WAV por CLI

Desde `9aaabb51`, `--trim` y `--describe-trim` buscan el primer y último fotograma en que algún canal supera el umbral y copian el PCM intermedio a otro WAV. Si ninguno lo supera, el WAV tiene cero fotogramas. Se devuelven longitud original e inicio conservado. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Windows recortó 8.195 fotogramas estéreo y cotejó tres desde 4.095 byte a byte. Referencia: `artifacts/wav-trim-reference-vithhg9i/reference.json`. Pasaron dos CTest, MCP y comandos de las guías. Ubuntu `portable-dsp-standalone` pasó para `27670061`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276168674/job/144850331300)

<a id="ローカルjsonとmcpでwavのdcオフセットを補正する"></a>
## Corregir desplazamiento DC por JSON local y MCP

Desde `08a3ba74`, JSON ofrece `describe_dc_removal` y `removeDcOffset`, y MCP `portable_dsp_wav_remove_dc_offset`. Devuelve desplazamientos en orden de canal y total de recortes. Windows comprobó mono, PCM estéreo y residuo, número de recortes y rechazo de sobrescritura. MCP independiente volvió a medir el WAV y coincidió con el informe. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Ubuntu CI de `9aaabb51` superó CTest y MCP stdio. Windows ejecutó el JSON de las guías y cotejó el PCM estéreo. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba verificar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47275765289/job/144849008712)

<a id="独立cliでwavのdcオフセットを補正する"></a>
## Corregir el desplazamiento DC de WAV desde la CLI

Desde `469ef105`, `--remove-dc-offset` y `--describe-dc-removal` restan la media de cada canal, redondean a PCM16 entero y escriben otro WAV. Devuelven el desplazamiento medido antes y después y el número de muestras recortadas. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Windows coincidió byte a byte con el PCM. Cuatro fotogramas mono quedaron con media cero. En 4.100 fotogramas estéreo hubo 2.050 muestras recortadas y residuos aproximados de −0,125008 y 0,125. Referencia: `artifacts/dc-removal-reference-ia21389v/reference.json`. Pasaron dos CTest, MCP y las guías. Ubuntu `portable-dsp-standalone` pasó para `31e8ecfa`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274918951/job/144846234130)

<a id="ローカルjsonとmcpでwavのdcオフセットを測る"></a>
## Medir desplazamiento DC por JSON local y MCP

Desde `0c081462`, JSON local y MCP aceptan `includeDcOffset` si el ejecutable lo admite. Con valor verdadero, añaden `dcOffsetLinear` por canal. Windows comprobó valores con signo, cero para rango vacío, rechazo de tipo inválido y compatibilidad con análisis y comparación predeterminados. El JSON de las guías dio 0,175 y −0,175 para cinco fotogramas desde 4.094. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Ubuntu CI de `469ef105` superó CTest y MCP stdio. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba probar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274473088/job/144844762140)

<a id="独立cliでwavのdcオフセットを測る"></a>
## Medir el desplazamiento DC de un WAV desde la CLI

Desde `d630b290`, `--inspect --include-dc-offset` devuelve la amplitud media con signo `dcOffsetLinear` por canal PCM16. Se puede combinar con un rango y ventanas de pico. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Windows comparó 4.101 fotogramas con desplazamientos globales `5129/32808` y `-769/4101`, y `7/40` y `-7/40` para cinco fotogramas desde 4.094. Se verificaron rango vacío, límites PCM16 y JSON predeterminado. Referencia: `artifacts/dc-offset-reference-0c8z097e/reference.json`. Pasaron dos CTest, MCP y las cuatro guías. Ubuntu `portable-dsp-standalone` pasó para `d64c1385`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273815411/job/144842598420)

<a id="mcpでモノラル変換したwavのレベルを測る"></a>
## Medir un WAV convertido a mono con MCP

Desde `efdbc178`, las cuatro guías pasan el nombre del WAV mono al análisis MCP. Windows ejecutó cada ejemplo. Coincidieron el pico 0,25 en los dos primeros fotogramas, silencio en los dos últimos y RMS global cercano a 0,1768. MCP verificó que el análisis conserva los bytes y el listado de la carpeta. [Reproducir la prueba](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

Ubuntu CI de `d630b290` superó la secuencia MCP. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba comprobar un cliente real de IA. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273340438/job/144841022205)

<a id="ローカルjsonとmcpからステレオwavをモノラルへ変換"></a>
## Convertir WAV estéreo a mono por JSON y MCP

Desde `c97b2fc6`, JSON ofrece `describe_downmix` y `downmix`, y MCP ofrece `portable_dsp_wav_downmix`. Se crea un WAV mono en la carpeta de audio y se devuelven los recuentos de canales, nombre y pico. CTest y MCP stdio en Windows comprobaron PCM, esquema, rechazo de entrada mono y de sobrescritura. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Ubuntu CI de `2b68fdb8` superó CTest y stdio. Windows ejecutó el JSON de las cuatro guías y cotejó el PCM. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272753160/job/144839067683)

JSON local analizó la mezcla mono de 4.101 fotogramas y coincidió con el pico 1,0 y RMS cercano a 0,505 independientes. Informe en `artifacts/downmix-reference-xs1if33m/downmix-inspect-iajnpboz/report.json`.

<a id="独立cliでステレオwavをモノラルへ変換"></a>
## Convertir WAV estéreo a mono desde la CLI

Desde `add0f74e`, `--downmix` y `--describe-downmix` promedian las muestras PCM16 izquierda y derecha y redondean los empates lejos de cero. El nuevo WAV mono conserva frecuencia y fotogramas y devuelve el pico medido. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Windows cotejó 4.101 fotogramas con SHA-256 PCM `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7`. Se probaron cancelación, límites, redondeo, límite de 4.096 fotogramas, entrada vacía y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías, y `portable-dsp-standalone` en Ubuntu para `c97b2fc6`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272414558/job/144837971231)

<a id="mcpでwavを切り出して両端にフェードをかける"></a>
## Extraer un WAV y aplicar fundidos mediante MCP

Desde `a60b281f`, las cuatro guías pasan a la llamada de fundido el nombre devuelto por la extracción. En Windows, los cuatro ejemplos produjeron los seis fotogramas PCM esperados a partir de ocho. El cliente independiente comprobó nombres japoneses, conservación de la fuente y el recorte, y rechazo de un fundido demasiado largo. [Reproducir la secuencia MCP](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

Ubuntu CI de `516b92c9` superó MCP. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba comprobar un cliente real de IA. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47271694297/job/144835574115)

Para pasar estéreo a mono, una referencia de 4.101 fotogramas incluye redondeo de empates lejos de cero, cancelación y límites con signo. El SHA-256 PCM `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` está en `artifacts/downmix-reference-xs1if33m/reference.json`. Quedaba implementar en `sdk/portable-dsp/examples/standalone/wav_gain.cpp` y comparar con la referencia.

<a id="ローカルjsonとmcpからwavにフェードをかける"></a>
## Aplicar fundidos WAV por JSON local y MCP

Desde `df1e299b`, JSON ofrece `describe_fade` y `fade`, y MCP `portable_dsp_wav_fade`. Crea un WAV en la carpeta y devuelve el nombre y pico medido. CTest y stdio Windows verificaron PCM, longitud inválida, solapamiento y conservación de salidas existentes. Las cuatro guías incluyen llamadas. [Aplicar fundidos a un WAV](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Ubuntu CI de `06053926` superó CTest y MCP. En Windows se extrajeron diez fotogramas desde 4.090 de 4.100 y se aplicaron fundidos a los dos primeros y tres últimos. Coincidieron los diez. Informe en `artifacts/fade-reference-n47jb99r/extract-fade-ji057ryn/report.json`. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270993698/job/144833266296)

<a id="独立cliでwavの先頭末尾にフェードをかける"></a>
## Aplicar fundidos al inicio y al final desde la CLI

Desde `b2d96bf4`, `--fade` y `--describe-fade` usan una ganancia lineal común, contando los extremos 0 y 1. Cero omite el fundido. Los de un fotograma y los cruces se rechazan antes de escribir. GainTimeline y GainSmoother conservan el estado. [Guía en cuatro idiomas](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Windows cotejó cinco fotogramas iniciales y nueve finales de 4.100 estéreo con SHA-256 PCM `c0134d25f284a0cb9c2d8f2647fd574f1da55113fe3cdf69d8bd02f940c31fc6`. Pasaron dos CTest, MCP y las guías, y `portable-dsp-standalone` en Ubuntu para `df1e299b`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270610271/job/144832032975)

<a id="mcpでwavを正規化して前後を比較"></a>
## Normalizar por MCP y comparar antes y después

Desde `ccd5cec9`, las cuatro guías incluyen un generador estéreo y dos llamadas MCP. El cliente Windows compara con el nombre devuelto por la normalización. Los dos primeros fotogramas pasan de 0,5 a 0,25 y de 1 a 0,5; los dos del final siguen en silencio. Ambos RMS se reducen a la mitad y se conservan bytes. [Reproducir la comparación](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

Ubuntu CI de `bbe044fe` superó MCP. Windows reprodujo código y JSON de las cuatro guías. Repetir con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaba un cliente de IA real. La publicación seguía en pausa. [Resultados de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269892291/job/144829641221)

Una referencia independiente de 4.100 fotogramas estéreo calcula fundidos lineales de cinco al comienzo y nueve al final. El SHA-256 PCM está en `artifacts/fade-reference-n47jb99r/reference.json`. Quedaba implementar en `sdk/portable-dsp/examples/standalone/wav_gain.cpp` y verificar extremos silentes y el límite de 4.096.

<a id="ローカルjsonとmcpからwavのピークを正規化"></a>
## Normalizar picos WAV mediante JSON local y MCP

Desde `2138361b`, JSON ofrece `describe_normalization` y `normalize`, y MCP `portable_dsp_wav_normalize`. Crea otro WAV en la carpeta configurada y devuelve objetivo, pico medido y ganancia. En Windows, dos CTest y un cliente MCP stdio verificaron PCM mono y estéreo exacto, nombres japoneses, objetivos inválidos, rutas externas y conservación de archivos. [Normalizar el pico WAV](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Ubuntu CI de `42c08a2d` superó `portable-dsp-standalone`. JSON en Windows también cambió el pico 0,5 a 0,75 en 4.100 fotogramas estéreo y 33 ventanas. Resultado en `artifacts/portable-dsp-wav-inspection-reference/normalization-comparison-ymtt5d79/comparison.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269360855/job/144827882047)
<a id="wavのピークを指定値に正規化"></a>
## Normalizar WAV a un pico objetivo

Desde `f50ab092`, `--normalize` calcula ganancia común a partir del máximo absoluto y devuelve pico medido y muestras recortadas. En Windows, de 0,5 a 0,75 coincidió con el SHA-256 PCM independiente. Se probaron límites positivos y negativos, objetivo cero, silencio o entrada vacía, objetivos inválidos y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías. [Normalizar el pico WAV](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

Ubuntu CI de `2138361b` superó `portable-dsp-standalone` con normalización. Repetir con `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268750407)

<a id="ローカルjsonとmcpからwavを切り出す"></a>
## Extraer rangos WAV por JSON local y MCP

Desde `724b506d`, se puede extraer PCM16 en la carpeta configurada. MCP en Windows comprobó esquema, PCM exacto, nombres japoneses, conservación de entrada y rechazo de sobrescritura. JSON rechazó rangos inválidos y rutas externas. Pasaron dos CTest, MCP y las guías. [Extraer un rango WAV](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Quedaba normalizar picos. Para repetir, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. La publicación seguía en pausa.

Ubuntu CI de `0235f76d` superó JSON y MCP. Para un pico de 0,5 y objetivo 0,75, la ganancia 1,5 y el SHA-256 independiente están en `artifacts/portable-dsp-wav-inspection-reference/peak-normalization-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268083147)

<a id="pcm16-wavの指定範囲を別のファイルに切り出す"></a>
## Extraer fotogramas PCM16 a un nuevo WAV

Desde `835ef34f`, la CLI `--extract` escribe el rango en otro WAV. En Windows, 4095–4097 coincidió byte a byte con el WAV independiente y su SHA-256. Se probaron rango completo, vacío al final, nombres japoneses, límites inválidos y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías. [Extraer un rango WAV](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

Ubuntu CI de `724b506d` superó extracción CLI y regresión MCP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267725240)

<a id="wavの解析範囲全体でrmsの変化を比較"></a>
## Comparar el cambio RMS de un rango WAV

Desde `f4fe54df`, CLI, JSON y MCP admiten RMS por canal en la comparación. Cinco fotogramas Windows con ganancia 0,5 coincidieron con diferencias independientes de −0,158113883 y −0,223606798. Se comprobaron picos, formato previo, cero para rangos vacíos, rechazo de RMS ausente y esquema. Pasaron dos CTest, MCP y las guías. [Incluir el cambio RMS](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

Quedaba extraer PCM16 exacto. Repetir MCP con `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. La publicación seguía en pausa.

Ubuntu CI de `c5a40ee4` superó ejemplos y RMS por MCP. El WAV y SHA-256 independientes de los fotogramas 4095–4097 están en `artifacts/portable-dsp-wav-inspection-reference`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267074269)

<a id="ローカルjsonとmcpから2つのwavを直接比較"></a>
## Comparar dos WAV directamente por JSON local y MCP

Desde `b7394bca`, una operación de solo lectura compara picos por ventana en la carpeta configurada. En Windows se comprobó signo, esquema, conservación de ficheros y rechazo de rutas externas y tasas distintas. Pasaron dos CTest, MCP y las guías. [Comparar directamente](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

Ubuntu CI de `d8ea1c50` superó comparación JSON y MCP. La referencia RMS de cinco fotogramas está en `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/rms-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47266421503)

<a id="wav加工前後の区間ピーク差をjsonで取得"></a>
## Exportar diferencias de pico WAV como JSON

Desde `6b85e77d`, el ejemplo devuelve pico original, procesado y diferencia por ventana. PCM independiente en Windows confirmó −0,25 y −0,5 en la primera ventana, cero en silencio y signo invertido al intercambiar entradas. Se comprobaron conservación, rechazo de sobrescritura, discrepancias, SVG, dos CTest, MCP y las guías. [Exportar diferencias de pico](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

Ubuntu CI de `b7394bca` superó las pruebas independientes y MCP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47265999624)

<a id="wav加工前後のピークを同じ時間軸で比較"></a>
## Comparar picos WAV antes y después

Desde `5e909c15`, la vista previa acepta dos análisis JSON. En Windows, la ganancia 0,5 dio PCM de media amplitud y SVG de media altura en las mismas coordenadas. Se rechazaron tasas, canales, rangos y ventanas distintos. Pasaron SVG de una entrada, Chrome, dos CTest, MCP y las guías. [Comparar formas de onda](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

Quedaba devolver diferencias por ventana como JSON. Repetir con `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa.

Ubuntu CI de `824885fc` superó regeneración y MCP. Las diferencias calculadas de PCM se guardaron en `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/delta-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47264606338)

<a id="wavの区間ピークをsvgで表示"></a>
## Dibujar picos de WAV en SVG

Desde `cba34c23`, el ejemplo Python dibuja las barras de cada canal desde JSON. En Windows, las ventanas de 2, 2 y 1 fotogramas dieron anchos 200, 200 y 100 y alturas acordes con los picos. Se verificó en Chrome, con regeneración idéntica, entradas inválidas o vacías y rechazo de sobrescritura. Pasaron dos CTest, MCP y las guías. [Dibujar la forma de onda](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

Quedaba comparar el antes y después en un mismo eje. Repetir con `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Faltaban IA externa y conexión remota. La publicación seguía en pausa.

Ubuntu CI de `014be7be` superó regeneración y MCP. La comparación en `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200` incluye análisis y SVG. Una lectura independiente confirmó que la ganancia 0,5 reduce a la mitad los cinco fotogramas. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47263603136)

<a id="wavの波形プレビュー向けに区間ピークを取得"></a>
## Obtener picos por ventana para una vista de onda

Desde `bc90e027`, el análisis devuelve inicio, cantidad real y picos de cada canal. En Windows se probaron 4095–4099 en ventanas de 2, 2 y 1, cruce de bloque, rango vacío, tamaño inválido y límite de 4096 ventanas. Pasaron dos CTest, valores y errores MCP y las cuatro guías. [Usar picos de la forma de onda](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

Quedaba dibujar la onda independiente. Para repetir MCP, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa.

Ubuntu CI de `acdfd449` superó ejemplos y MCP. `artifacts/portable-dsp-wav-inspection-reference/preview-layout-reference.json` asigna anchos 200, 200 y 100 a ventanas de 2, 2 y 1 en un total de 500. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47261930615)

<a id="wavの指定フレームだけを解析"></a>
## Analizar solo un rango de fotogramas WAV

Desde `a2e67643`, CLI, JSON y MCP aceptan inicio y longitud. En Windows, tres fotogramas desde 4095 de 4.100 coincidieron con picos 0,5/1,0 y RMS 0,408248290463863/0,577350269189626. Se probaron cero fotogramas al final, rangos inválidos, análisis completo y ganancia. Pasaron dos pruebas, MCP y las cuatro guías. [Seleccionar el rango de análisis](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Quedaban los picos por ventana. Para repetir, usar `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` y `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa.

Ubuntu CI de `cb7749a6` superó ejemplos y MCP. La referencia de cinco fotogramas desde 4095 en ventanas de dos se guardó en `artifacts/portable-dsp-wav-inspection-reference/envelope-reference.json`. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47259809478)

<a id="wavの解析ゲイン結果にmcpの出力スキーマを追加"></a>
## Añadir esquemas MCP para análisis y ganancia WAV

Desde `a3a4695f`, la lista MCP incorpora esquemas de éxito de análisis y ganancia. Un cliente Windows verificó respuestas reales y rechazo de medidas fuera de rango y estructuras incorrectas. Quedaba seleccionar los fotogramas.

Ubuntu CI de `3d72429d` superó ejemplos y esquemas. En `artifacts/portable-dsp-wav-inspection-reference`, tres fotogramas desde 4095 tienen RMS aproximado 0,408248290463863 a la izquierda y 0,577350269189626 a la derecha. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258844690)

<a id="pcm16-wavのピークとrmsをclimcpで取得"></a>
## Medir pico y RMS de WAV PCM16 por CLI y MCP

Desde `d40854dd`, CLI `--inspect`, JSON `inspect` y MCP `portable_dsp_wav_inspect` comparten lector RIFF PCM16 en solo lectura y formato de resultado. Cuatro fotogramas estéreo a 48 kHz dieron picos 0,5/1,0 y RMS 0,3535533905932738/0,5. En Windows pasaron dos pruebas independientes y MCP con cruce de bloque en 4.100 fotogramas, mono, entrada vacía o dañada, conservación de bytes y ganancia. Se actualizaron las cuatro guías. [Medir pico y RMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Ubuntu superó las pruebas independientes y MCP. Para repetir, usar `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`. Faltaban IA externa y acceso remoto. La publicación seguía en pausa. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258511632)

<a id="ローカルmcpからportable-dspのwav処理を呼ぶ"></a>
## Invocar Portable DSP WAV mediante MCP local

Desde `6cae72d7`, un adaptador separado expone la ganancia WAV por MCP. Se fija MCP Python SDK 1.30.0 (MIT) en un entorno aparte y se reutilizan entradas, procesamiento y errores. Un cliente JSON-RPC Python 3.12 en Windows comprobó inicialización 2025-11-25, descubrimiento, nombres japoneses, PCM, resultados estructurados y rechazo de sobrescritura, rutas externas y ganancia inválida. Se comprobaron dos pruebas independientes y las guías en cuatro idiomas. [Instrucciones de conexión](../sdk/portable-dsp/README.md#connect-a-local-mcp-client) · [MCP Python SDK oficial](https://github.com/modelcontextprotocol/python-sdk/tree/v1.30.0)

El CI Ubuntu de `12f82099` superó MCP independiente y C++ y WAV autónomos. También pasaron CLAP Ubuntu y el validador Windows. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47257646696)

Quedaba añadir análisis PCM16 de solo lectura con pico y RMS por canal. Para repetir MCP, usar `python -B examples/standalone/test_wav_gain_mcp.py <WAV executable>`. La conexión a aplicaciones de IA externas, la comunicación remota y reabrir CLAP en un DAW real seguían pendientes. La publicación seguía en pausa.

Se creó una prueba estéreo a 48 kHz de cuatro fotogramas en `artifacts/portable-dsp-wav-inspection-reference`. Dividiendo PCM16 por 32768, los picos esperados son 0,5 a la izquierda y 1,0 a la derecha; RMS 0,3535533905932738 y 0,5.

<a id="ローカルの外部ツールにwav処理を公開"></a>
## Exponer el procesamiento WAV a herramientas externas locales

Desde `25a9169c`, un adaptador local permite consultar y procesar WAV mediante JSON UTF-8. La consulta refleja formatos y rango de ganancia del ejecutable nativo. Recibe nombres dentro del directorio configurado y devuelve archivo nuevo y resultado o un código de error. Dos pruebas del consumidor con Python 3.12 en Windows comprobaron nombres japoneses, PCM, rutas absolutas y ascendentes, nombres de dispositivo, entrada ausente y rechazo de sobrescritura. Pasó la generación de las cuatro guías. [Herramienta JSON local](../sdk/portable-dsp/README.md#use-the-local-json-tool)

El CI Ubuntu de `45bb6b4a` superó cuatro pruebas del núcleo y dos del consumidor, incluido el rechazo de enlaces simbólicos a WAV fuera del directorio. Pasaron CLAP en Ubuntu y su validación independiente en Windows. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47256689281)

Quedaba conectar la interfaz a MCP por stdio y comprobar consulta, proceso y errores desde otro cliente. Para repetir, usar `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Faltaban REST y reabrir CLAP en un DAW real. La publicación seguía en pausa.

<a id="外部pythonプロセスからportable-dspのwav処理を呼ぶ"></a>
## Invocar el procesamiento WAV desde un proceso Python externo

Desde `4e58a6ee`, un ejemplo con la biblioteca estándar de Python ejecuta la herramienta en un proceso separado. `--json-errors` devuelve códigos versionados. Pasaron dos CTest con la biblioteca instalada en Windows. Se verificaron descubrimiento, PCM, JSON y errores por ganancia inválida, entrada ausente, WAV dañado, formato no admitido, salida existente y ejecutable ausente. Pasó la generación de la guía en cuatro idiomas. [Cliente Python externo](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

El CI Ubuntu de `e6c30acd` superó cuatro pruebas del núcleo y dos independientes, incluido el cliente Python externo. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47255804945/job/144782678416)

Quedaba exponer descubrimiento y ejecución a herramientas locales por `sdk/portable-dsp/examples/standalone/wav_gain_client.py`. Para repetir, usar `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`. Reabrir un proyecto CLAP seguía requiriendo un DAW aislado. La publicación seguía en pausa.

<a id="portable-dspのwav処理とパラメーターを取得"></a>
## Consultar las capacidades y parámetros del procesamiento WAV

Desde `f9f2f4f2`, `portable_dsp_wav_gain --describe` devuelve operación, revisiones del contrato y resultado, audio y número de canales admitidos, y unidad, representación y rango de ganancia. Pasaron cuatro pruebas del núcleo y dos independientes en Windows. Los valores límite produjeron las muestras esperadas. Quedaba verificar la consulta, ejecución y errores estructurados desde un cliente externo. [Instrucciones de uso](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

El CI Ubuntu de `6baf5a7e` superó cuatro pruebas del núcleo y dos independientes. Un aviso de GCC por los atributos de la función de cierre se resolvió envolviendo el cierre en una lambda. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254961970)

<a id="portable-dspでwavを加工する独立cli"></a>
## Procesar WAV con una CLI independiente de Portable DSP

Desde `e64b6392`, `portable_dsp_wav_gain` usa Portable DSP instalado para leer PCM16 mono o estéreo, aplicar ganancia lineal y escribir un WAV aparte y JSON. Clang 23.1.6 en Windows superó cuatro pruebas del núcleo y dos del consumidor. La biblioteca estándar de Python comprobó 4.100 fotogramas estéreo, JSON, recorte mono, bloques auxiliares impares, nombres japoneses, entradas truncadas y rechazo de sobrescritura. Pasó la generación de las cuatro guías. [Aplicar ganancia a un WAV](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

El CI de `f9f2f4f2` superó las pruebas independientes y CLAP en Ubuntu y la validación CLAP en Windows. Quedaban MCP, REST, otros formatos y reapertura CLAP en un DAW real. La publicación seguía en pausa. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254671339)

<a id="clapの状態復元と処理中のオートメーションを検証"></a>
## Comprobar la restauración CLAP durante la automatización

Desde `643cc847`, el anfitrión de prueba pausa el hilo de audio al leer eventos y restaura la misma ganancia, 0,5, en el hilo principal. Al reanudar, la automatización aplica 0 al bloque actual y el bloque siguiente usa 0,5. Pasaron el anfitrión Windows, `clap-validator` 0.4.1 y las guías en cuatro idiomas. [Guardar y restaurar la ganancia CLAP](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

El CI 47252970247 para `244f418e` superó los trabajos CLAP e independiente de Ubuntu, y el anfitrión y validador Windows. Se rechazó una variante local que no actualizaba la revisión. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47252970247)

REAPER 7.86 en entorno aislado agotó el tiempo de escaneo de VST3 al arrancar antes de ejecutar la prueba del proyecto. Quedaba verificar guardado, reapertura y PCM en un entorno limpio. Los archivos de preparación estaban en `artifacts/reaper-786-test`. La publicación seguía en pausa.

<a id="独立clap検証をwindows-ciに追加"></a>
## Añadir validación CLAP independiente al CI de Windows

Desde `4b06c25b`, una prueba opcional usa `clap-validator` 0.4.1 oficial. Windows comprobó el SHA-256 del ZIP y ejecutó 44 pruebas del efecto. Pasaron 32, 12 no aplicaban y no hubo fallos ni avisos. Se probaron bytes del estado, I/O parcial y automatización con posiciones de muestra. Las instrucciones en cuatro idiomas y CI usan la misma distribución. Faltaba reabrir un proyecto de DAW real. La publicación seguía en pausa. [Ejecutar la validación CLAP independiente](../sdk/portable-dsp/README.md#run-independent-clap-validation)

La ejecución 47247740907 para `3642f390` superó la validación independiente en Windows y los trabajos CLAP y sin CLAP en Ubuntu. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47247740907)

<a id="clapゲインの状態を保存して別インスタンスで復元"></a>
## Guardar la ganancia CLAP y restaurarla en otra instancia

Desde `5cc6de7f`, `clap.state` guarda y restaura la ganancia con un registro versionado de 12 bytes e I/O parcial repetida. Un anfitrión Windows verificó el 0,5 guardado, estado y audio de una nueva instancia y notificación al anfitrión. Probó errores de lectura/escritura, versión incorrecta, valores no finitos y bytes sobrantes. Una lectura inválida preservó la ganancia. Se actualizó la guía en cuatro idiomas. Faltaba reabrir un proyecto en un DAW real. La publicación seguía en pausa. [Guardar y restaurar la ganancia CLAP](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

La ejecución Ubuntu 47246977958 para `b5ae1246` superó guardado y restauración CLAP y las pruebas independientes sin CLAP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246977958)

<a id="portable-dspの任意clapゲインエフェクトを試作"></a>
## Crear un prototipo de efecto de ganancia CLAP opcional con Portable DSP

Desde `8b9a40ae`, un proyecto CMake independiente solo requiere Portable DSP instalado y CLAP 1.2.7 oficial. Aplica Gain Float32 estéreo por fotograma y conserva el último valor si coinciden. Un anfitrión Windows cargó el `.clap` real y verificó salidas separadas, procesamiento en el mismo búfer, rechazo de eventos y cambios de parámetros. Las cabeceras se fijaron en `29ffcc273be7c7c651f6c9953b99e69700e2387a`. Se añadió CI Ubuntu y guía en cuatro idiomas. Quedaban el DAW real, el estado y una interfaz propia. La publicación seguía en pausa. [Ejemplo CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

La ejecución 47246172335 para `d46dd54d` superó carga y audio en el trabajo Ubuntu de CLAP y la ejecución independiente sin CLAP. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246172335)

<a id="portable-dspで別々の入力出力バッファーを扱う"></a>
## Utilizar búferes separados de entrada y salida

Desde `ceb25228`, el suavizador y el retardo por canal admiten salidas separadas. Se conservan las entradas independientes y solo se permite procesar en el mismo búfer si coincide exactamente y es del mismo canal. Se rechazan de antemano solapamientos parciales, entre canales y entre salidas. Windows comprobó igualdad de muestras, bloques mixtos, reintentos e historial del retardo. Pasaron cuatro pruebas y la aplicación con biblioteca instalada. Se actualizó la guía en cuatro idiomas. Faltaban anfitriones y tiempo real. La publicación seguía en pausa. [Contrato de salida separada](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

La ejecución 47245174093 para `12eb78da` superó compilación, pruebas, instalación y aplicación independiente en Ubuntu. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47245174093)

<a id="portable-dspでチャンネル別の音声バッファーを処理"></a>
## Procesar búferes separados por canal en Portable DSP

Desde `2b5abe32`, `GainSmoother` y `Delay` procesan cada array Float32 con `process_planar`. Los resultados coincidieron con el audio intercalado y el cambio de disposición conservó el estado. Se rechazaron canales nulos, eventos fuera de rango y números de canales incompatibles sin cambiar estado ni muestras. Pasaron cuatro pruebas Windows, una aplicación instalada y el trabajo independiente Ubuntu anterior 47243500937. Faltaba verificar anfitriones reales y tiempo real. La publicación seguía en pausa. [Procesar búferes separados por canal](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

La ejecución 47244326725 para `a63e504a` superó compilación, pruebas, instalación y aplicación independiente en Ubuntu. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47244326725)

<a id="portable-dspでシーク直後のゲインを復元"></a>
## Restaurar la ganancia de Portable DSP tras un salto

Desde `8bef4aa9`, `GainTimeline::restore_before` recupera el estado del suavizador justo antes del fotograma de reanudación sin reprocesar audio. Un evento en el punto de salto queda para el bloque ordinario. En Windows se reinició en cada uno de 14 fotogramas y coincidió con la reproducción continua. También se comprobaron rampas en curso, cambios de objetivo, el límite de 64 bits y ganancias iniciales inválidas. Pasaron tres pruebas, un consumidor de la biblioteca instalada y la generación de la guía en cuatro idiomas. Faltaba verificar anfitriones y tiempo real. La publicación seguía en pausa. [Restaurar la ganancia tras un salto](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

<a id="portable-dspでゲインの予定を音声ブロックに割り当てる"></a>
## Asignar cambios de ganancia programados a bloques de Portable DSP

`e58d0fff`. `GainTimeline` convierte fotogramas absolutos del anfitrión en `GainRampEvent` relativos al bloque. Los puntos del límite van al desplazamiento cero del siguiente bloque. Si falta capacidad, devuelve la cantidad necesaria sin consumir eventos y se puede reintentar el mismo bloque. Windows verificó posiciones mayores que 2 a la 53, límites de 64 bits e igualdad al procesar entero o por tramos. Pasaron tres pruebas, una aplicación independiente y la generación de la guía en cuatro idiomas. Restaurar el suavizador tras un salto y conectar un anfitrión nativo quedaron para después. La publicación oficial seguía en pausa. [Asignar ganancia programada a bloques](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks)

<a id="portable-dspでブロックをまたぐゲインのランプを処理"></a>
## Aplicar rampas de ganancia entre bloques con Portable DSP

`c87343ed`. `GainSmoother` lleva la ganancia de amplitud lineal al objetivo desde el fotograma del evento en el número de fotogramas indicado. Conserva el estado entre bloques y parte de la última ganancia aplicada si cambia el objetivo. El reinicio admite un valor fijo. En Windows se comprobaron procesamiento completo y dividido, interrupciones, bloques vacíos, reinicio y conservación ante eventos inválidos. Pasaron dos pruebas de biblioteca y una aplicación instalada. Se actualizaron ejemplos y diagramas en cuatro idiomas. Faltaba verificar la integración y el tiempo real. La publicación oficial seguía en pausa. [Aplicar rampas entre bloques](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

<a id="portable-dspでフレーム単位のゲイン変更を処理"></a>
## Aplicar cambios de ganancia en fotogramas concretos con Portable DSP

`3bf6e7b2`. `process_gain_events` cambia la ganancia de todos los canales desde un fotograma indicado. Los eventos justo en el límite van al desplazamiento cero del bloque siguiente. El procesamiento estéreo de una vez y por bloques coincidió en audio y ganancia transferida. Los eventos fuera de rango, repetidos, desordenados o no finitos se rechazan antes de cambiar muestras o estado. Pasaron dos pruebas Windows y una aplicación con la biblioteca instalada. Se actualizó la guía gráfica en cuatro idiomas. Quedaban la entrega desde el anfitrión y el contrato de suavizado. La publicación oficial seguía en pausa. [API de eventos de ganancia](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block)

<a id="portable-dspの単体cに固定長ディレイを追加"></a>
## Añadir un retardo fijo a Portable DSP C++ independiente

`cf4b999a`. `ProcessSpec` configura frecuencia, longitud máxima de bloque y canales. `Delay` retarda un número entero de fotogramas. La preparación reserva el historial y el procesamiento no asigna memoria. Procesar el estéreo de una vez o en tres bloques dio la misma salida y cola. Las llamadas inválidas conservaron el historial y el reinicio partió del silencio. Pasaron dos pruebas de Windows y una aplicación con la biblioteca instalada. La guía en cuatro idiomas añade ejemplo y diagrama. Faltaba verificar el anfitrión y el tiempo real. La publicación oficial seguía en pausa. [Retardar una señal entre bloques](../sdk/portable-dsp/README.md#delay-a-stream-across-blocks)

<a id="portable-dspの単体c実行を開始"></a>
## Ejecutar Portable DSP en una aplicación C++ independiente

`90b1b967`. El plan incorpora Portable DSP como componente independiente de OSTF SDK. En Windows se copió solo `sdk/portable-dsp` para compilar, probar e instalar con Clang 23.1.6 y CMake. Una aplicación C++ separada usó el destino instalado y produjo dos fotogramas estéreo `0.25, -0.25, 0.5, -0.5`. Se añadieron la guía en cuatro idiomas y el aviso MIT. El CI independiente en Ubuntu quedaba tras el envío a develop. Faltaban verificar adaptadores, tiempo real y migración de Studio. Quedaba diseñar el contrato de frecuencia, longitud máxima, preparación y reinicio. La publicación oficial seguía en pausa. [Vista previa de C++ independiente](../sdk/portable-dsp/README.md)

<a id="拡張wavヘッダーの整数pcmを照合できるようにした"></a>
## Verificar PCM entero con cabecera WAV extensible

`305510f1`. Los controles PCM de TypeScript y Python admiten `WAVE_FORMAT_EXTENSIBLE` entero de uno o dos canales con igual profundidad válida y almacenada. Verifican tamaño de extensión, subtipo y máscara de canales. La comprobación del DAW leyó un WAV mono de 16 bits y cotejó sus muestras y SHA-256 original. Pasaron 84 pruebas de MusicXML, la regresión estéreo de 24 bits en TypeScript y 64 casos de congelación entre SDK. Se actualizaron la guía en cuatro idiomas y el contrato de la API. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Guía de diagnóstico de DAW](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics) · [Especificación de la cabecera WAV extensible](https://learn.microsoft.com/en-us/windows/win32/api/mmreg/ns-mmreg-waveformatextensible)

<a id="dawの出音検証でriffwaveの構造も確認"></a>
## Comprobar la estructura RIFF/WAVE al verificar audio de DAW

`17748e3f`. El verificador usa los controles PCM RIFF/WAVE del SDK. Una tasa de bytes incoherente, un bloque de datos duplicado o bytes tras RIFF producen `wav-invalid` aunque coincidan las muestras. Se aceptan bloques auxiliares bien alineados. Pasaron localmente 83 pruebas de MusicXML y doce diagnósticos a 12 y 48 kHz. La guía en cuatro idiomas documenta la etiqueta de formato 1. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Diagnósticos de audio](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics)

<a id="daw診断を48-khzでも照合"></a>
## Comprobar los diagnósticos de DAW también a 48 kHz

`844a58c6`. La prueba genera seis casos a 12 y 48 kHz e incluye la frecuencia comprobada en el JSON de `--check`. El caso incorrecto de 48 kHz declara 12 kHz en la cabecera y conserva los fotogramas. Pasaron los doce casos locales y `expectations.json` a 12 kHz conservó exactamente sus bytes. Ubuntu ejecuta ambas frecuencias por separado y guarda los informes. La guía en cuatro idiomas incluye el comando de 48 kHz. La publicación oficial seguía en pausa. [Reproducir los diagnósticos](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)

La ejecución 47236406998 para `576311bb` pasó a ambas frecuencias y guardó los informes. Faltaba capturar audio de un DAW independiente. Cuando hubiera un adaptador, quedaba comparar audio e historial con la solicitud de 48 kHz. [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47236406998)

<a id="dawアダプターの保存タイミング証跡を必須にできるようにした"></a>
## Poder exigir al adaptador evidencias de guardado y temporización

`3e33d1b3`. `run-adapter --require-evidence` exige historial, aceptación de temporización antes y después del conflicto y el MusicXML original. Los registros se cotejan con los OSTFP guardados y las ausencias se agrupan en JSON. La ruta que solo comprueba audio mantiene las evidencias opcionales. Pasaron 82 pruebas locales de ambas rutas y se cotejaron comandos y enlaces en cuatro idiomas. La ejecución anterior 47235036012 superó seis diagnósticos. La distribución Ubuntu se detuvo por traducciones pendientes. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Exigir evidencias al adaptador](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#require-adapter-evidence)

<a id="dawの書き出し診断を4言語で案内"></a>
## Explicar los diagnósticos de exportación del DAW en cuatro idiomas

La ejecución 47233073116 para `28e45e31` superó los diagnósticos, la distribución de Windows y macOS y las pruebas nativas de Ubuntu y macOS. La distribución Ubuntu se detuvo en la revisión de documentación. Una guía en cuatro idiomas relaciona seis procedimientos y sus códigos. Los seis pasaron localmente, incluido deshacer caducado con código 2 y revisiones 3 y 2. Quedaba usar el informe de `tools/render_reader_editions.py collect` para revisar términos, números y posiciones de muestras de MusicXML. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Guía de diagnóstico en cuatro idiomas](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) · [Resultados de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47233073116)

<a id="daw診断のci成功を確認しオフライン配布資料のリンクを修正"></a>
## Confirmar los diagnósticos y reparar los enlaces de distribución sin conexión

La ejecución 47232017411 para `276ab9cf` superó el trabajo separado de diagnóstico y guardó sus seis informes JSON. La distribución Ubuntu superó el índice y se detuvo por un enlace externo al borrador de congelación en la especificación sin conexión. Se retiró esa sección de la entrada de la especificación y se regeneraron las cuatro ediciones. Pasaron localmente los esquemas candidatos y la estructura de distribución. La descripción general conserva el enlace. El nuevo informe por archivo e idioma confirmó los mismos 4.999 textos pendientes en 21 archivos. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Resultados de diagnóstico y distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47232017411)

<a id="ciを止めていたapi用例へのリンクを修正"></a>
## Reparar los enlaces a ejemplos de API que detenían CI

La ejecución 47231389051 de GitHub Actions para `42edd05e` falló en la comprobación de vigencia de la API TypeScript en los tres sistemas. Los puntos de llamada se habían desplazado y se regeneraron las páginas TypeScript y JavaScript. Pasaron localmente el índice y los seis diagnósticos. El diagnóstico de DAW pasó a un trabajo Ubuntu separado para poder consultar su propio resultado. El catálogo anterior a la nota aún tenía 4.990 traducciones pendientes. Quedaba revisar ese trabajo y completar el catálogo. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [CI antes de reparar los enlaces](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47231389051)

<a id="developのciで診断再現データを照合"></a>
## Comprobar los diagnósticos de DAW en el CI de develop

`35abf899`. La verificación Ubuntu del SDK genera y ejecuta los seis casos de diagnóstico y conserva el JSON. El mismo comando pasó localmente. Quedaba revisar el resultado de GitHub Actions y usar una solicitud de 48 kHz cuando hubiera exportaciones reales. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar los datos de diagnóstico](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="6つの診断例を実際の検証コマンドで一括照合"></a>
## Ejecutar seis casos de diagnóstico con la CLI de verificación

`d2087c8f`. `--check` ejecuta los seis casos y coteja los códigos de salida y los campos JSON de stdout o stderr. Emite un resultado JSON para cada caso aunque falle alguno. Restaurar solo el WAV ausente hizo que únicamente ese caso dejara de producir su error esperado. Quedaba automatizar el comando y conservar el JSON en el CI de develop. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar los datos de diagnóstico](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="アダプター向けの診断再現データを追加"></a>
## Añadir diagnósticos reproducibles para adaptadores

`17119917`. Una prueba a 12 kHz reproduce seis casos sin abrir un DAW. Un WAV ausente, frecuencia incorrecta, etapa incorrecta, revisión de deshacer caducada, aceptación antigua y JSON de historial inválido devolvieron los códigos y campos esperados. Pasaron 81 pruebas de MusicXML. Quedaba ejecutarlos juntos en CI. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar los datos de diagnóstico](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="証跡ファイルの読み取りエラーを切り分け"></a>
## Distinguir los errores de lectura de evidencias

`8458c94e`. Los errores de sintaxis, codificación y tamaño del JSON se distinguen de discrepancias en el historial o la aceptación. Se indica línea y columna, el desplazamiento en bytes o el límite, según el caso. Las evidencias opcionales se leen antes de comparar el audio. Pasaron 81 pruebas de MusicXML y las pruebas sintéticas a 12 y 48 kHz en ambos SDK. Quedaban ejemplos reproducibles de códigos y campos para adaptadores. El audio de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="保存履歴と受け入れ記録の失敗箇所をjsonで返す"></a>
## Devolver en JSON el punto de fallo del historial y la aceptación

Desde `fb90fac4`, para el historial se indican la operación y el campo fallidos, junto con los valores esperados y reales. Para la aceptación se indica el lado del conflicto, la etapa cotejada y las huellas OSTFP y MusicXML. La CLI detectó una acción de deshacer con una revisión antigua y reutilización de la aceptación anterior al conflicto. Pasó la autoprueba sintética a 48 kHz en ambos SDK. Quedaba separar la codificación o sintaxis JSON inválida del contenido que no coincide. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="wav書き出しの設定違いとアダプターの失敗を区別"></a>
## Distinguir los ajustes de exportación WAV y los fallos del adaptador

Desde `fffd70df`, las diferencias de frecuencia, canales, profundidad y número de fotogramas muestran valores esperados y reales. Hay códigos distintos para cabeceras inválidas, PCM truncado, archivos ausentes, salida fallida y tiempo de espera. Pasaron las pruebas sintéticas a 12 y 48 kHz en ambos SDK. Quedaba distinguir en JSON las etapas fallidas y los valores esperados y reales de los historiales y aceptaciones. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="取り違え診断をアダプター向けのjsonでも返す"></a>
## Devolver diagnósticos de archivos intercambiados como JSON

Desde `af3fda7f`, el verificador incorpora `--diagnostics-json`. Los códigos distinguen estado OSTFP, WAV de origen modificado, enlace de recursos y discrepancia de audio. El resultado puede incluir el primer fotograma distinto y candidatos coincidentes. El verificador emite un único JSON aunque el adaptador escriba en stderr. Pasaron 72 pruebas de MusicXML y la autoprueba sintética a 48 kHz de ambos SDK. Quedaba estructurar errores de ajustes, archivos ausentes y tiempos de espera. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Usar diagnósticos JSON](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="ostfpの保存段階と録音の参照先を診断"></a>
## Diagnosticar etapas erróneas del OSTFP y enlaces de las grabaciones

Desde `afdc9a63`, si se entrega un OSTFP de otra etapa, se muestra la etapa que coincide, aunque esté recomprimido. Si se conservan los dos WAV y solo cambia el enlace de una región, se muestran región, canal e ID de recurso real y esperado. Pasaron 70 pruebas de MusicXML y la autoprueba sintética a 48 kHz en ambos SDK. Quedaba devolver los diagnósticos como JSON para adaptadores. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Diagnosticar archivos intercambiados](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="書き出したwavのチャンネルと保存段階の取り違えを診断"></a>
## Diagnosticar un WAV exportado con canal o etapa incorrectos

Desde `afafadc9`, si cambia un WAV fuente dentro del OSTFP, se muestran nombre, canal y SHA-256 real y esperado. Si el render de un canal difiere, se comparan todos sus fotogramas con los WAV de referencia restantes. En una prueba, el WAV del guardado contenía el audio del guardado en conflicto. El diagnóstico mostró tanto el guardado en conflicto como deshacer porque coincidían. Pasó la autoprueba sintética a 48 kHz en ambos SDK. Quedaba diagnosticar etapas OSTFP y enlaces de recursos distintos. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Diagnosticar archivos intercambiados](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="アダプターの部分出力と時間切れを検出"></a>
## Detectar salidas parciales y tiempos de espera del adaptador

Desde `df53ee5b`, el verificador enumera todos los OSTFP, WAV y MusicXML que faltan. Rechazó un adaptador sintético que terminó con éxito sin tres archivos y comprobó los diagnósticos de tiempo agotado y código de salida 7. Se conservan las salidas parciales para inspección. Pasaron 66 pruebas de MusicXML y la autoprueba a 48 kHz en ambos SDK. Quedaba detectar etapas o canales intercambiados. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Ejecutar y verificar un adaptador](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="指定したdawアダプターを実行しその出力を照合"></a>
## Ejecutar un adaptador de DAW y cotejar su salida

Desde `14cde333`, el comando valida entradas y SHA-256, ejecuta un adaptador local y verifica los OSTFP, WAV y registros opcionales de guardado y aceptación. Un adaptador sintético de 48 kHz pasó en ambos SDK. Se rechazaron cambios de entrada, un destino existente y una aceptación caducada devuelta a pesar de una salida con éxito. Pasaron 64 pruebas de MusicXML. Quedaban las salidas parciales y los tiempos de espera. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Ejecutar y verificar un adaptador](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="外部daw向けに操作と出力を定義した依頼を生成"></a>
## Generar una solicitud con pasos y salidas para un DAW externo

Desde `beb009dc`, a 12 y 48 kHz, `prepare` registra los SHA-256 de OSTFP y MusicXML, seis operaciones con un conflicto y los nombres de cinco OSTFP y diez WAV. La solicitud no pide salida para el guardado rechazado. Define que deshacer restaura el estado del otro editor y rehacer el estado tras importar el tempo. Se verificaron las huellas a ambas frecuencias y pasaron 61 pruebas de MusicXML. Quedaba ejecutar un adaptador local y verificar su salida. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Solicitud para un adaptador externo](../examples/sdk/musicxml-playback/README.md#capture-adapter-request)

<a id="daw向けの再現データ一式を出力"></a>
## Exportar el conjunto completo para reproducir la verificación del DAW

Desde `502d5bfc`, el anfitrión de referencia exporta cinco OSTFP guardados en SQLite, diez WAV sintéticos, el historial, los registros de aceptación, MusicXML y la procedencia de la captura. El verificador estándar reabre los 19 archivos a 48 kHz y los dos SDK coinciden. La exportación conserva destinos existentes y la etiqueta de datos de referencia. Pasaron 60 pruebas de MusicXML. Quedaba incluir los nombres y pasos en una solicitud legible por máquinas. Todavía no se había capturado audio de un DAW independiente. La publicación oficial seguía en pausa. [Exportar la captura de referencia](../examples/sdk/musicxml-playback/README.md#export-the-reference-capture)

<a id="競合前後のテンポ受け入れ記録を照合"></a>
## Verificar las aceptaciones de tempo antes y después del conflicto

Desde `c7bcef5c`, el verificador coteja ambos registros con el OSTFP entregado y el MusicXML original. Detecta un registro caducado tras mover una grabación, un MusicXML reformateado y posiciones revisadas ausentes del guardado o de rehacer. La prueba sintética a 48 kHz comprobó el historial y las aceptaciones juntos. Pasaron 60 pruebas de MusicXML. Quedaba exportar los guardados reales del anfitrión de referencia junto con ambos registros. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Cotejar la evidencia de la nueva revisión](../examples/sdk/musicxml-playback/README.md#submitted-review-proof)

<a id="提出された保存履歴を5時点のostfpと照合"></a>
## Cotejar un historial de guardado con cinco estados de OSTFP

Desde `9244e69d`, la comprobación opcional verifica que el guardado rechazado conserva la revisión y que el reintento, deshacer y rehacer apuntan a revisiones y ZIP correctos. Se puede cotejar un ZIP de deshacer recomprimido si el historial registra su propio SHA-256. Ambos SDK verificaron el ejemplo sintético a 48 kHz y pasaron 58 pruebas de MusicXML. Quedaba verificar las aceptaciones anteriores y posteriores al conflicto. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Formato del historial de guardado](../examples/sdk/musicxml-playback/README.md#submitted-save-trace)

<a id="sqliteに保存したostfpを出音の検証に接続"></a>
## Verificar el audio con los OSTFP guardados en SQLite

Desde `c00f62ee`, las autopruebas de 12 y 48 kHz usan los guardados SQLite del anfitrión de referencia. Si otro editor guarda primero el desplazamiento de una grabación, el candidato y la aceptación caducados se rechazan antes de revisar de nuevo. Se leen cinco OSTFP de SQLite, incluidos guardado, deshacer y rehacer. Los SDK coinciden en identidades ZIP y posiciones. Pasaron 55 pruebas de MusicXML. Los WAV por canal eran sintéticos. Quedaba cotejar historiales externos con los ZIP. Todavía no se había capturado audio de un DAW independiente. La publicación oficial seguía en pausa. [Verificar el guardado y el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="提出されたostfpを両sdkで照合"></a>
## Cotejar los OSTFP entregados en ambos SDK

Desde `5a918798`, el comando sin conexión comprueba Visit nativo en Python y puede comprobar los mismos bytes en JavaScript. La prueba sintética a 48 kHz registró SHA-256 distintos para el ZIP recomprimido de guardado y el ZIP de rehacer generado por el SDK, con posiciones coincidentes en ambos SDK. Pasaron 55 pruebas de MusicXML y el caso de conflicto por desplazamiento. Quedaba conectar la prueba de 48 kHz con guardado, deshacer y rehacer en SQLite. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Verificar el guardado y el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="48-khzのsdk候補と再圧縮したostfpを照合"></a>
## Cotejar candidatos del SDK y OSTFP recomprimidos a 48 kHz

Desde `827237a2`, la autoprueba abre candidatos de guardado y rehacer a 12 y 48 kHz. Al recomprimir con DEFLATE el candidato de 48 kHz, se conserva el orden obligatorio de los dos primeros miembros del ZIP. Cambia el SHA-256, mientras el estado, los WAV de origen y el audio por canal coinciden. Se rechaza un proyecto con el segundo WAV original modificado y su hash actualizado. Pasaron 55 pruebas de MusicXML. Quedaba comparar en ambos SDK la reproducción de OSTFP entregados. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Ejecutar la comprobación a 48 kHz](../examples/sdk/musicxml-playback/README.md#capture-at-48-khz)

<a id="48-khzのdaw書き出しを照合できるようにする"></a>
## Verificar exportaciones del DAW a 48 kHz

Desde `94e5770b`, la prueba añade fuentes a 48 kHz y exportación PCM16 mono, y conserva la versión a 12 kHz. Python y JavaScript coincidieron en las posiciones de cinco etapas y dos canales a ambas frecuencias. Tras guardar a 48 kHz, la segunda grabación empieza en el fotograma 43200 y agota su fuente en el 59200. Pasaron 53 pruebas de MusicXML. Quedaba probar candidatos del SDK y ZIP recomprimidos. Todavía no se había capturado audio de un DAW independiente. La publicación oficial seguía en pausa. [Verificar el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="daw検証のフレーム位置を両sdkで照合"></a>
## Comparar en ambos SDK las posiciones de fotogramas para verificar el DAW

Desde `39d39e9c`, visit nativo de Python y JavaScript coincidió en cinco etapas y dos canales. El verificador muestra el primer fotograma distinto, los valores real y esperado y el error máximo. La entrada sintética reveló un retraso de un fotograma en 10800 y audio inesperado en 15000. Pasaron 52 pruebas de MusicXML. Quedaba añadir 48 kHz para los DAW que no exportan a 12 kHz. La salida de un DAW independiente seguía sin verificar. La publicación oficial seguía en pausa. [Verificar el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="dawの保存ファイルとチャンネル別wavを照合する手順を追加"></a>
## Añadir una forma de cotejar guardados del DAW y WAV por canal

Desde `966bb830`, una comprobación sin conexión sigue un cambio de tempo, deshacer y rehacer en dos canales. Inspecciona cinco OSTFP y diez WAV mono y coteja WAV de origen, inicios, fotogramas de origen e intervalos de silencio. Pasaron 52 pruebas de MusicXML y la CLI. El verificador detectó un fotograma de retraso, sonido en un intervalo de silencio y una acción de deshacer que revirtió también la posición del otro editor. Faltaba obtener audio de un DAW real y la publicación seguía en pausa. Quedaba contrastar los valores esperados con Visit nativo de ambos SDK. [Verificar los guardados y el audio del DAW](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="録音の配置を変更した相手の編集をundo後も保持"></a>
## Conservar tras deshacer la posición elegida por otro editor

Desde `ed3dfb9a`, un guardado en conflicto desplaza la segunda grabación del tick 1440 al 720. La nueva posición cruza el cambio a 144 BPM y una nueva revisión recalcula tiempos e intervalos de silencio. La grabación comienza a los `144/173` segundos tras el cambio de tempo y a los `3/4` segundos tras deshacer. Guardar, deshacer y rehacer conservan el tick elegido por el otro editor y ambos WAV. Los SDK coincidieron en ZIP y registros SQLite, y pasaron 48 pruebas de MusicXML. Quedaba definir un método para cotejar los guardados y el audio por canal de un DAW real. La publicación seguía en pausa. [Reproducir el conflicto al desplazar una grabación](../examples/sdk/musicxml-playback/README.md#multiple-recordings-move)

<a id="別の編集者が差し替えたwavを再確認とundoで保持"></a>
## Conservar el WAV reemplazado por otro editor al revisar y deshacer

Desde `d03dae2c`, otro editor modifica una muestra en el rango de lectura del segundo WAV, actualiza los hashes de Production y Manifest y guarda primero. Core, el primer WAV y las posiciones permanecen iguales. Ambos anfitriones rechazan el candidato antiguo y registran el hash nuevo al revisar de nuevo. Reaplicar, deshacer y rehacer conservan el WAV nuevo. Coincidieron ZIP y registros SQLite y pasaron 48 pruebas de MusicXML. Quedaba probar un conflicto de posición de la segunda grabación. Faltaba probar un DAW real y la publicación seguía en pausa. [Reproducir un conflicto por reemplazo de WAV](../examples/sdk/musicxml-playback/README.md#multiple-recordings-replacement)

<a id="複数録音のテンポ変更で保存競合とundoredoを照合"></a>
## Cotejar conflictos de guardado del tempo, deshacer y rehacer con varias grabaciones

Desde `3166c6cf`, ambos SDK reprodujeron que otro editor guardara primero el Manifest de un OSTFP con dos WAV. Aunque Core permaneció igual, la aceptación antigua caducó y solo se guardó un candidato revisado de nuevo. Deshacer y rehacer restauraron los ZIP exactos y conservaron las posiciones, WAV, tempos posteriores y signos de ambos canales. Python y JavaScript cotejaron los registros SQLite de la otra implementación. Pasaron 48 pruebas de MusicXML. Quedaba probar el reemplazo exclusivo del segundo WAV. Faltaba probar un DAW real y la publicación seguía en pausa. [Guardar y restaurar varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)

<a id="複数の録音を確認した記録からostfp候補を生成"></a>
## Generar un OSTFP candidato tras revisar varias grabaciones

Desde `14fced30`, el registro de aceptación de varias grabaciones permite generar un OSTFP candidato. Al reabrirlo se cotejan canal, posición, fotogramas de origen y WAV de cada región. La comparación de bytes solo encontró cambios en los BPM iniciales y los hashes de referencia afectados. JavaScript abrió el candidato y cotejó ambos canales con otro OSTFP de prueba. Pasaron 48 pruebas de MusicXML y la CLI. Quedaban los conflictos de guardado, deshacer y rehacer. Faltaba verificar la salida de un DAW real y la publicación seguía en pausa. [Generar el candidato con varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

<a id="複数の録音をまとめて確認済みとして記録"></a>
## Registrar la aceptación de varias grabaciones juntas

Desde `1b306d54`, un comando de referencia de Python registra la aceptación de toda la comparación y coteja los SHA-256 del OSTFP, Core, MusicXML y cada WAV original. Rechazó el cambio de una muestra del segundo WAV, un guardado exclusivo del Manifest y un cambio de orden de los WAV en el registro. Pasaron 47 pruebas de MusicXML, la emisión y revalidación por CLI y el cotejo de vistas previas en ambos SDK. Quedaba generar el candidato volviendo a comprobar todas las grabaciones aceptadas. Faltaba verificar la salida de un DAW real y la publicación seguía en pausa. [Aceptar y revalidar varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

<a id="チャンネルごとに異なるwavを使う録音の位置を両sdkで照合"></a>
## Cotejar grabaciones con WAV distintos en ambos SDK

Desde `7aa7ef84`, un OSTFP enlaza WAV independientes de 8.000 y 11.025 Hz. La vista previa de Python antes y después del cambio coincidió con Visit nativo de JavaScript. La segunda grabación se desplazó y conservó el rango `[1000,5000)` y `95/1764` segundos de silencio. Pasaron 45 pruebas de MusicXML, el cotejo previo de fotogramas y comp y dos ejemplos con una región. Quedaba definir un registro de aceptación para todas las regiones y WAV. Faltaba verificar la salida de un DAW real y la publicación seguía en pausa. [Cotejar varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="同じテンポ変更が複数の録音に与える影響を比較"></a>
## Comparar el efecto de un cambio de tempo sobre varias grabaciones

Desde `ae8cee26`, el ejemplo de Python incorpora `--all-recordings`. Se comprobaron dos grabaciones en canales distintos. La segunda queda dentro del tramo de 144 BPM y se desplaza en la línea de tiempo, con la misma duración y el mismo fotograma final de origen. Pasaron 45 pruebas de MusicXML y dos ejemplos de guardado y restauración en ambas implementaciones. La revisión de varias regiones era de solo lectura. Quedaba verificar dos WAV distintos con Visit nativo de JavaScript. Faltaba la prueba en un DAW real y la publicación seguía en pausa. [Reproducir la comparación de varias grabaciones](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="録音区間の途中でテンポが切り替わる場合の保存と復元"></a>
## Guardar y restaurar una grabación que atraviesa un cambio de tempo

Desde `22f89c41`, una prueba introduce un cambio a 144 BPM en el tick 960, dentro de la grabación. JavaScript lee los BPM de Core como un valor racional y coteja el tiempo de reproducción entre tramos con los fotogramas obtenidos por el SDK. Python y JavaScript coincidieron en el conflicto, la reaplicación, deshacer y rehacer, las posiciones en segundos, las identidades WAV y ZIP y los registros SQLite. También se repitió la prueba anterior. Quedaba ampliar la revisión de solo lectura a varias grabaciones. Faltaba comprobar la salida de un DAW real y la publicación seguía en pausa. [Reproducir la prueba de tempo de grabación](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済み録音テンポの保存と復元を両sdkで照合"></a>
## Cotejar el guardado y la restauración del tempo aceptado en ambos SDK

Desde `4ac3af4c`, el anfitrión de JavaScript contrastó la aceptación con el ZIP, Core, MusicXML y WAV originales y reprodujo un conflicto de guardado, la reaplicación, deshacer y rehacer. Las identidades ZIP, posiciones e intervalos de silencio coincidieron con Python en cada paso. Cada implementación abrió la base SQLite de la otra y comprobó cuatro registros de guardado correcto y la ausencia de registro para el rechazo. Quedaba comparar una región con otro cambio de tempo dentro. Faltaba comprobarlo en un DAW real y la publicación seguía en pausa. [Reproducir la prueba en ambos anfitriones](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポを条件付き保存とundoに接続"></a>
## Conectar el tempo aceptado con el guardado condicional y deshacer

Desde `4c5c5b1a`, el anfitrión de referencia de Python reprodujo un conflicto en el que otro editor guardó solo el Manifest. El registro de aceptación caducó aunque Core seguía igual. Solo se pudo guardar un candidato reconstruido tras revisar de nuevo. Deshacer y rehacer restauraron el ZIP, la posición de la grabación y los intervalos de silencio de cada etapa. El WAV y los signos de tempo de la partitura coincidieron. Quedaba cotejar los registros y la posición de reproducción nativa en JavaScript. La publicación oficial seguía en pausa. [Guardar y restaurar el tempo de la grabación](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポからostfp候補を生成"></a>
## Generar un OSTFP candidato con el tempo aceptado para la grabación

Desde `b7dd2877`, el comando de referencia vuelve a comprobar el registro de aceptación y actualiza los BPM iniciales de reproducción y los hashes de referencia afectados. Conserva los ticks, el rango de fotogramas de origen, los tempos posteriores, los signos de notación y el WAV. Pasaron seis pruebas, la generación por CLI, el rechazo de registros obsoletos, la validación del esquema 6.0 y la relectura del WAV y de la posición nativa en JavaScript. Quedaban pendientes el guardado condicional, deshacer y rehacer. La publicación oficial seguía en pausa. [Generar el candidato con el tempo aceptado](../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)
