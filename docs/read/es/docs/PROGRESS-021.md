<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-021.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 2001–2024

<a id="開発記録19012000を参照できるようにする"></a>
## Recuperar el acceso a los registros 1901–2000

Desde `21d5e8e3` en develop, los cuatro índices enlazan con los registros 1901–2000. La página japonesa conserva el texto original y la inglesa incluye la verificación registrada en aquel momento. Las páginas en español y chino simplificado resumen cada entrada y enlazan a su evidencia en el mismo commit. El siguiente paso es cotejar las páginas faltantes y los enlaces existentes. [Índice del historial](PROGRESS.md)

<a id="最近の開発記録を4言語で復元する"></a>
## Recuperar el historial reciente

Desde `784500a1` en develop, el generador puede actualizar un archivo del historial sin renumerar los anteriores. Los cuatro índices enlazan los registros 2001–2023 sobre Portable DSP, la audición de Phrase y la persistencia de Tools. Se conservaron las filas anteriores. El siguiente paso es comprobar los archivos restantes de la misma manera. [Índice del historial](PROGRESS.md)

<a id="portable-dspの4言語マニュアルを揃える"></a>
## Sincronizar los cuatro manuales de Portable DSP

Desde `d87902be` en develop, los cuatro manuales cubren paso de banda, rechazo, EQ de campana, WAV de 24 bits, consulta de formatos por MCP y reproducción de OSTFP. Se comprobaron 321 bloques de código, 231 anclas de origen y 351 enlaces locales, incluidos los selectores de idioma. La comprobación exige que los ejemplos y las anclas coincidan con el original. Pasaron las pruebas de distribución de Windows y macOS y las de Portable DSP. Ubuntu se detuvo en la comprobación global de traducciones: faltaban 14.365 de 49.503 segmentos. Después se cotejará el historial generado con las ediciones existentes. [Manual de Portable DSP](../sdk/portable-dsp/README.md) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

<a id="sdkの4言語apiリファレンスを再生成する"></a>
## Regenerar las referencias de la API del SDK

Desde `02e56c56` en develop, se revisaron los textos de automatización guardada, Providers de generación, compás y validación de candidatos. Las 164 páginas generadas no tenían traducciones pendientes. Se comprobaron nombres, ejemplos, selectores de idioma y 63.331 enlaces locales. Las cuatro guías de operaciones incluyen seis resúmenes de congelación y enlazan a los contratos y ejemplos originales. Pasaron Portable DSP y la distribución de Windows y macOS; Ubuntu se detuvo en la comprobación global de traducciones. Quedan la guía completa y el historial. El siguiente paso es cotejar el manual de Portable DSP. [Referencia de la API por idioma](../../../../sdk/reference/README.es.md) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

<a id="music-generation-engineの4言語資料を文書索引につなぐ"></a>
## Enlazar las cuatro ediciones de Music Generation Engine

Desde `2f07cc3a` en develop, las cuatro ediciones existentes se registran como un documento. Al dejar de recopilar sus fuentes por duplicado, las traducciones pendientes bajaron de 18.802 a 15.946. Se comprobaron los cuatro índices, los selectores, diez anclas comunes, los enlaces locales y los enlaces de la API hacia cada idioma. Aún faltan traducciones y páginas de historial, y quedan ejemplos antiguos. Se restaurarán las demás ediciones a partir del catálogo. [Propuesta de diseño](../../../MUSIC_GENERATION_ENGINE.es.md)

<a id="wavツールの対応形式をmcpから取得する"></a>
## Consultar los formatos WAV por MCP

Desde `2e2545ae` en develop, `tools/list` publica los formatos de entrada y salida de los filtros y las herramientas WAV independientes. Pasaron las pruebas de ambos servidores en Windows. Identificaron PCM de 24 bits en 32 como solo de entrada y la inspección como una operación sin formato de salida. Portable DSP en Ubuntu pasó la prueba anterior de PCM de 24 bits en 32. Tras corregir los enlaces de API, pasaron Windows y macOS. Ubuntu superó el empaquetado y luego se detuvo con 18.715 segmentos sin traducir. Después se cotejará esa diferencia con el catálogo anterior. [Consulta de formatos](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

<a id="32ビット枠に格納された24ビットwavを処理する"></a>
## Filtrar WAV de 24 bits en un contenedor de 32 bits

Desde `b9d4fe74` en develop, cinco filtros WAV admiten 24 bits válidos en PCM WAVE_FORMAT_EXTENSIBLE de 32 bits. Escriben PCM24 empaquetado e indican `sourceContainerBits: 32`. En Windows con Python 3.12, la CLI y MCP generaron archivos idénticos para la misma señal en ambos contenedores. Se rechazaron PCM de 32 bits, relleno no nulo y entradas truncadas sin escribir salida. Pasaron las pruebas de las DLL anterior y actual. El siguiente paso es comprobar GitHub Actions y armonizar los formatos declarados con las herramientas existentes. [Guía de uso](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

<a id="python-apiリファレンスのサンプル参照を更新する"></a>
## Actualizar los enlaces a ejemplos de la API Python

Desde `3e684023` en develop, se regeneraron los enlaces a las líneas de ejemplo de `inspect_native_ostfp_candidate` y `render_portable_dsp_serial`. Windows reprodujo el fallo de distribución antes de la corrección y después pasó la comprobación de solo lectura con `tools/check_public_api_index.mjs`. El siguiente paso es comprobar la distribución y PCM24 en CI. [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="ハイパスとローパスで24ビットwavを処理する"></a>
## Procesar PCM24 con filtros paso alto y paso bajo

Desde `d7f8a48f` en develop, paso alto y paso bajo aceptan y escriben PCM24 empaquetado. En Windows, con 481 fotogramas estéreo, el paso bajo conservó valores de continua con signo menores que un paso PCM16 y el paso alto los eliminó. Los bloques de 256 fotogramas en CLI y 127 en MCP dieron archivos idénticos con ambas DLL. Pasó Portable DSP; la distribución detectó texto obsoleto en la API Python de audio. Se comprobará con `tools/check_public_api_index.mjs`. [Guía de uso](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="3種類のフィルターで24ビットwavを処理する"></a>
## Procesar PCM24 con tres filtros WAV

Desde `2d9cb5e6` en develop, el EQ de campana, el rechazo y el paso de banda admiten PCM24 empaquetado en CLI y MCP local. En Windows, paso de banda conservó la señal mono menor que un paso PCM16, con resultados idénticos en bloques de 257 y 1024 fotogramas. Se comprobaron el relleno RIFF impar, la derivación de 0 dB idéntica, la atenuación del rechazo y la ausencia de salida si la entrada estaba truncada. PCM16 pasó con ambas DLL y Ubuntu pasó la reproducción OSTFP. Después se reutilizará esta E/S en paso alto y paso bajo. [Uso de PCM24](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

<a id="バンドパスをostfpに保存して再生する"></a>
## Reproducir un paso de banda en OSTFP

Desde `45ca264b` en develop, la comparación Biquad incluye `--band-pass`. En Windows Python y JavaScript coincidieron en 4.800 fotogramas estéreo Float64 a 48 kHz, y el redondeo a Float32 coincidió con la ABI de C. Con Q 5 se midieron 0,000 dB a 1200 Hz y −28,092 dB a 6000 Hz. Ambos validadores dieron cero diagnósticos y pasaron las tres comparaciones Python previas. Se comprobará Ubuntu y el uso compartido de E/S PCM24. Queda pendiente una DAW independiente. [Procedimiento de comparación](../sdk/portable-dsp/README.md#band-pass-biquad-project)

<a id="バンドパスをwavとローカルmcpから使う"></a>
## Añadir paso de banda para WAV y MCP

Desde `c40c753e` en develop, la CLI WAV PCM16 y `portable_dsp_wav_band_pass` en MCP aíslan una banda. En Windows con estéreo a 48 kHz se midieron 0,000 dB a 1200 Hz y −28,099 dB a 6000 Hz. La CLI con bloques de 1024 fotogramas y MCP con 257 produjeron WAV idénticos. Se verificaron valores inválidos, protección frente a sobrescritura y ausencia en la DLL anterior. Pasó el CI nativo de Ubuntu, Windows y macOS. El siguiente paso es añadir reproducción OSTFP en `examples/sdk/compare-high-pass-biquad.py`. [WAV y MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

<a id="portable-dspで周波数帯を取り出す"></a>
## Diseñar un paso de banda en Portable DSP

Desde `7ccea7f8` en develop, C++, la ABI de C y Python ofrecen diseño de paso de banda. En Windows pasaron 14 pruebas nativas y nueve de Python con cada DLL. A 48 kHz y Q 5, 1200 Hz dio 0 dB dentro de la tolerancia y 6000 Hz conservó menos del 5% de la amplitud. Float32 coincidió para 257 y 1024 fotogramas. Los valores inválidos en C conservaron los coeficientes. La prueba anterior de rechazo OSTFP y MCP pasó en Ubuntu, con trabajos WAV completados en Windows y macOS. Después se comprobará el CI y se conectará WAV. [Ejemplo de paso de banda](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

<a id="ノッチフィルターをostfプロジェクトに保存して再生する"></a>
## Reproducir un filtro de rechazo en OSTFP

Desde `2ac10d54` en develop, `--notch` amplía la comparación Biquad. En Windows, Python y JavaScript coincidieron en 4800 fotogramas estéreo Float64 a 48 kHz; el redondeo a Float32 coincidió con la ABI de C. Con Q 1, los últimos 50 ms dieron −92,133 dB a 60 Hz y −1,597 dB a 120 Hz. Los validadores no emitieron diagnósticos y pasaron los ejemplos paso alto y de campana. Queda por comprobar `portable-dsp-standalone` en Ubuntu y una DAW independiente. [Comparación de OSTFP](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

<a id="ノッチフィルターをwavとローカルmcpから使う"></a>
## Aplicar un filtro de rechazo a WAV y por MCP

Desde `053fd2e4` en develop, la CLI PCM16 y `portable_dsp_wav_notch` usan el mismo procesador. En Windows, el RMS a 60 Hz bajó más de 75 dB en los últimos 100 ms de estéreo a 48 kHz; a 120 Hz cambió −0,076 dB. CLI con 1024 fotogramas y MCP con 257 produjeron WAV idénticos. Se verificaron ajustes inválidos, protección frente a sobrescritura y ausencia en la DLL antigua. Pasaron la suite de la DLL antigua y el CI nativo previo en Ubuntu, Windows y macOS. Quedan el CI actual y una DAW independiente. Después se comparará el filtro guardado con `examples/sdk/compare-high-pass-biquad.py` y su complemento JavaScript. [Ejemplo de WAV y MCP](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [Resultado de CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

<a id="portable-dspでノッチフィルターの係数を作る"></a>
## Diseñar coeficientes de rechazo

Desde `a6281992` en develop, C++, la ABI de C y Python diseñan el rechazo por frecuencia y Q. En Windows pasaron 14 pruebas nativas y ocho de Python y se comprobó la ausencia en la DLL anterior. A 48 kHz, los últimos 100 ms dieron −153,6281 dB a 60 Hz y −0,0765 dB a 120 Hz en otro canal. El resultado coincidió byte a byte con 257 y 1024 fotogramas. Se mantuvo el hash del OSTFP de campana anterior. Ubuntu pasó la reproducción previa y los validadores de ambos SDK. Después se comprobará el CI y se conectará con WAV y MCP. [Ejemplo de rechazo](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

<a id="ピーキングeqをostfプロジェクトに保存して再生する"></a>
## Reproducir el EQ de campana en OSTFP

Desde `757ed729` en develop, `--peaking-eq` guarda coeficientes independientes en un OSTFP de 48 kHz. Dos ejecuciones en Windows produjeron los mismos archivos y muestras. Python y JavaScript coincidieron en los 4800 fotogramas estéreo Float64 y Float32 coincidió con la ABI de C independiente. La ganancia fue +6,000 dB a 1200 Hz y +0,241 dB a 6000 Hz. Ambos validadores dieron cero diagnósticos y pasó el paso alto anterior. Ubuntu pasó el ejemplo anterior de WAV y MCP. Queda probar la nueva reproducción OSTFP en Ubuntu. [Procedimiento de reproducción](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

<a id="ピーキングeqをwavとローカルmcpから使う"></a>
## Aplicar EQ de campana a WAV y por MCP

Desde `5161b52b` en develop, la CLI PCM16 y MCP local ofrecen EQ de campana. En Windows con estéreo a 48 kHz se midieron +6,000 dB a 1200 Hz y +0,241 dB a 6000 Hz. MCP con 257 fotogramas y CLI con 1024 coincidieron byte a byte. A 0 dB la salida fue idéntica a la entrada. Un centro o Q inválido no escribió un archivo y se conservaron las salidas existentes. La DLL anterior publicó paso alto sin el EQ nuevo. Después se comprobará MCP en Linux y se reproducirán los coeficientes en un Biquad de OSTF. [Entrada WAV y MCP](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

<a id="portable-dspでピーキングeqの係数を作る"></a>
## Diseñar coeficientes de EQ de campana

Desde `ea60f838` en develop, `design_peaking_eq` acepta centro, Q y ganancia en C++, la ABI de C y Python. En Windows Release pasaron 14 pruebas nativas y siete de Python. A 48 kHz, +6 dB a 1200 Hz dio aproximadamente 1,995 veces la amplitud de entrada; Float32 coincidió con bloques de 257 y 1024 fotogramas. Se comprobaron ajustes inválidos y redondeo cerca de polos inestables. Pasó la audición anterior de notas cortas en Ubuntu. Se comprobarán Linux y macOS y la conexión con E/S WAV y MCP. [Ejemplo de EQ](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

<a id="短いノートを元の長さの中で試聴する"></a>
## Escuchar notas cortas dentro de su duración guardada

Desde `13dff15f` en develop, la audición ajusta el ataque y la liberación comunes a la nota seleccionada más corta. Pasaron 12 pruebas en Windows. Una nota de bajo de 200 fotogramas en el segundo compás de 6/8 usó 100 fotogramas para el ataque y 100 para la liberación. La vía directa y MCP coincidieron en los 90000 fotogramas y hubo silencio tras la nota. Se conservaron los hashes WAV existentes. Después se comprobará en `portable-dsp-standalone`. [Procedimiento de audición](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

<a id="生成したフレーズのパートを選んで試聴する"></a>
## Escuchar partes de una Phrase generada

Desde `39614b13` en develop, la audición directa y MCP aceptan `--part`. Pasaron 11 pruebas en Windows; si una parte no existe, no se escribe salida. En el segundo compás de 6/8 con cambio de tempo, solo el bajo con velocidad dio 90000 fotogramas estéreo idénticos. Se conservaron los hashes de las mezclas completas con y sin velocidad. El diagrama de compases y pistas también sirve para el solo. Ubuntu pasó la audición previa con velocidad. Después se comprobará la selección en `portable-dsp-standalone`. [Procedimiento de audición](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [CI de Ubuntu](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

<a id="試聴でノートのベロシティーを反映する"></a>
## Aplicar la velocidad guardada de las notas

Desde `b270a5d8` en develop, la audición directa y MCP aceptan `--note-velocity`. Pasaron diez pruebas en Windows. El segundo compás de 6/8 con cambio de tempo y velocidades 64 produjo los mismos 90000 fotogramas estéreo PCM16 a 48 kHz con bloques MCP de 257 y directos de 4096. La ganancia normal conservó el hash del WAV. El diagrama sigue siendo válido porque el ajuste solo modifica la ganancia de cada nota. Linux había comprobado las evidencias de Windows y macOS. Después se comparará la audición en `portable-dsp-standalone`. [Procedimiento de audición](../../../MUSIC_GENERATION_ENGINE.es.md#audition-four-composed-bars) · [CI de Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

<a id="再起動後に保存済みデバイスとの対応を照合する"></a>
## Comprobar los vínculos de dispositivos tras reiniciar

Desde `b3569871` en develop, el host nativo enumera los identificadores de canal y dispositivo guardados para cada instancia. En Windows, VST3 y CLAP pasaron guardado, reinicio, deshacer y repetición con `--require-device-bindings`. Se rechazaron registros que compartían, intercambiaban u omitían vínculos conservando los ID de producto. Linux había cotejado el commit de origen y el comprobador de Windows y macOS. Después se comprobarán dos instancias AUv3 del mismo producto y su repetición en Linux. [CI de Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [Procedimiento de verificación](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="公開した検証記録を作成コミットと照合する"></a>
## Cotejar la evidencia publicada con su commit de origen

Desde `7884dc3a` en develop, `--source-commit` registra el SHA de fabricación en ambos hosts de CI. Linux comprueba ese SHA y la identidad del archivo del verificador. En Windows, VST3 y CLAP registraron y comprobaron el SHA de prueba y rechazaron cambios del SHA o hash del comprobador. Los registros previos siguen funcionando en el modo predeterminado. El trabajo Linux anterior reprodujo evidencias de Windows y macOS. Después se revisará el CI con SHA y el mismo método en otro host. [CI de Linux](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
