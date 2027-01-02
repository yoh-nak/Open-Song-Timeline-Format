<a id="ostf-60-開発計画"></a>
# Plan de desarrollo de OSTF 6.0

[![English](../../../images/nav/lang-en.svg)](../../en/docs/DEVELOPMENT_PLAN.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/DEVELOPMENT_PLAN.ja.md) [![Español](../../../images/nav/lang-es.svg)](DEVELOPMENT_PLAN.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/DEVELOPMENT_PLAN.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../DEVELOPMENT_PLAN.ja.md)



<a id="ostf-toolsの実装を優先"></a>
## La implementación de los OSTF Tools.

Se publicó el SDK 0.13.0 tras verificar la compatibilidad con 0.12.0 y la distribución en tres entornos. Para el SDK 1.0 se definirán las operaciones y los entornos cubiertos por las garantías de estabilidad y se comprobarán las API públicas y los paquetes del propio commit candidato. La interoperabilidad de OSTF Tools con un DAW independiente se verifica con los registros de operaciones de ese DAW. [Registro de publicación del SDK 0.13.0](../../../releases/receipts/SDK-0.13.0.json) · [Verificación por grupo de API](../sdk/API_ARCHITECTURE.ja.md#sdk-1-0-evidence)

Los adaptadores de OSTF Tools se centran en VST3, CLAP y Audio Units (AU). Las pruebas de referencia de Audio Units usan AUv3 en macOS.

AAX queda fuera de la especificación, la implementación y las pruebas de conformidad de los adaptadores. Un valor `aax` existente en una Production Session identifica el formato de un dispositivo guardado.

La prueba de referencia de VST3 en Windows confirmó que cambiar de suscripción descarta las notificaciones anteriores y sigue las revisiones dentro del nuevo alcance de lectura. El siguiente paso es reproducir el cambio en una DAW independiente junto con la edición, el guardado y Deshacer. [Diagrama de la prueba nativa](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

La prueba de referencia de WAL en Windows cubrió la reapertura tras guardar la velocidad, la reconexión de VST3, la edición del título, Deshacer y Rehacer, y la aplicación de una propuesta VST3 tras Rehacer con rechazo de una propuesta fuera del permiso. [Diagrama y código de referencia](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

Queda una prueba de interoperabilidad de sincronización en una DAW de terceros. El verificador compara las notificaciones y lecturas de dos suscripciones reales con el OSTFP guardado y reabierto. El entorno actual carece de un adaptador compatible y la ejecución requiere una integración en la DAW. Si la prueba detecta un defecto, vuelve a ejecutar las comprobaciones pertinentes tras corregirlo. [Verificar la sincronización en una DAW externa](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="audio-analysis"></a>
## Análisis de audio

Ofrecer medidas independientes de nivel y espectro para efectos, complementos de análisis, pistas, mezcladores e instrumentos. La detección de tono y la separación de fuentes son opcionales.

Compartir mediciones de referencia para restauración, diagnóstico y comparación de efectos. Evaluar por separado zumbidos, clics, recortes, sibilancia, compatibilidad mono y enmascaramiento antes de corregirlos.

Conservar el canal y la capa originales de cada frase. Evaluar por separado la identificación de hablantes, la alineación de letras, la búsqueda de regiones y la exportación de subtítulos revisados.

Evaluar los ataques sobre fondos sostenidos aparte de los silencios. Comparar con marcas revisadas de percusión, respiración y consonantes antes de editar.

Comparar cancelación mono y niveles suavizados por banda. Medir por separado la entrada PCM y la lectura en directo y probar bloques variables.

Desarrollar Audio Analysis como componente común del SDK. Definir primero ventanas PCM, relojes y estimaciones ausentes. Desarrollar la edición de tono y la separación de fuentes junto con sus análisis especializados. Verificar la identidad del audio antes de reutilizar resultados.

Verificar resúmenes de onda por ID de marcador de banda sin exportar PCM.
Verificar propuestas de marcadores antes de escuchar por ID.
Verificar propuestas de marcadores para rangos simultáneos con Source Tick exacto y evidencia por banda, sin editar.
Verificar la extracción sincronizada de PCM estéreo y mono para intervalos simultáneos del historial guardado.
Verificar la reevaluación de umbrales de correlación con el historial guardado sin releer el audio.
Verificar la duración de la correlación negativa simultánea sin duplicar cuadros entre bandas.
Agrupar intervalos negativos superpuestos conservando la evidencia de cada banda.
Verificar intervalos continuos de correlación negativa por banda con umbrales de nivel y límites de cuadros.
Verificar umbrales por canal para señalar correlaciones de bandas débiles conservando las mediciones.
Verificar la correlación sin retardo por banda junto al balance con señales en fase, invertidas y silenciosas.
Verificar balance de energía y diferencias de nivel por banda, incluidos canales silenciosos.
Verificar RMS y dBFS por banda de cada canal con muestras independientes.
Verificar el RMS por banda normalizado por cuadros reales, incluido el último tramo parcial.
Verificar la conversión opcional a Source Tick de todos los límites del historial con cambios de tempo y el documento original.
Verificar la evolución de la retención por banda con rangos de cuadros y totales de la selección.
Verificar la retención por banda en toda la selección sin exigir pérdidas detectadas, incluso con silencio y señales en fase.
Comparar energía de entrada y energía mono por banda, incluidas bandas silenciosas.
Verificar las pérdidas mono por banda de frecuencia con tonos sintéticos independientes.
Verificar la clasificación de intervalos por energía perdida en mono.
Verificar una sola lectura del WAV al comparar varios intervalos con márgenes independientes.
Verificar márgenes de escucha limitados a la selección medida.
Verificar la extracción sincronizada de PCM estéreo y mono de un intervalo detectado en una selección guardada sin marcadores.
Verificar cambios de umbral sin releer audio en mediciones guardadas y rechazar datos alterados o selecciones obsoletas.
Detectar pérdidas mono en selecciones estéreo sin avisos previos y verificar silencios y ventanas finales cortas.
Verificar la medición estéreo de banda completa y la potencia mono conservada en rangos arbitrarios de fotogramas sin avisos previos.
Comparar el intervalo estéreo original con una escucha mono sincronizada y verificar la potencia de la semisuma frente a las mediciones guardadas.
Verificar el PCM de escucha de un intervalo de pérdida mono con los fotogramas originales y detectar cambios en el audio.
Recuperar las ventanas de medición de un intervalo de pérdida mono y rechazar rangos modificados o referencias obsoletas.
Comparar intervalos y resultados completos de pérdida mono, conservando fotogramas, Source Tick y referencias a mediciones. Medir ambos tamaños JSON.
Reevaluar los umbrales de pérdida mono con ventanas verificadas sin repetir el análisis PCM y comparar con un análisis nuevo.
Verificar límites opcionales de potencia de entrada y duración mínima de pérdidas mono, incluidas ventanas finales cortas y huecos.
Identificar ventanas consecutivas por debajo del umbral de potencia mono conservada elegido, excluyendo el silencio y manteniendo los fotogramas originales.
Verificar el cambio de nivel al mezclar a mono con la semisuma PCM y distinguir silencio de cancelación completa.
Comparar las medidas estéreo de los marcadores solos y de las escuchas con contexto y verificar sus intervalos originales.
Verificar la medición estéreo conjunta de las selecciones sin duplicar fotogramas solapados ni incluir huecos.
Revisar la correlación y Mid/Side sobre ventanas completas de escucha y verificar con PCM original, incluido el silencio en uno o ambos canales.
Verificar un número limitado de pares L/R simultáneos para la visualización estéreo frente a los fotogramas originales.
Comparar las vistas guardadas con la propuesta actual y detectar cambios o resultados obsoletos antes de reutilizarlas.
Comparar ventanas combinadas con el cálculo directo sobre PCM a menor resolución, incluidos empates y finales cortos.
Revisar los resúmenes de onda existentes y verificar los extremos por canal con los intervalos originales seleccionados.
Verificar la recuperación de varios ID en orden con un solo análisis y rechazar duplicados.
Verificar la extracción de PCM por ID de candidato y rechazar selecciones obsoletas al cambiar la posición o el análisis.
Crear candidatos de marcadores de revisión con fotogramas, intervalos Source Tick y evidencia sin aplicar ediciones.
Relacionar los intervalos verificados con Source Tick mediante la posición explícita del fotograma cero y el reloj sin deformación.
Recalcular los intervalos desde el WAV y los ajustes para verificar la evidencia guardada antes de la escucha.
Verificar los intervalos de escucha con tramas PCM de archivos WAV estéreo y rechazar identidades de origen distintas.
Verificar márgenes de escucha sin sobrepasar intervalos analizados, colas pendientes ni saltos.
Agrupar intervalos superpuestos para escucha conservando la evidencia por banda y separando fuentes y saltos.
Crear intervalos de revisión a partir de avisos y distinguir interrupciones y lecturas no disponibles.
Vincular los cambios de aviso por banda con los fotogramas originales en bloques variables, saltos y lecturas no disponibles.
Comparar umbrales de activación y desactivación para alertas estéreo con silencio y niveles bajos.
Comparar falsas inversiones y demora de detección según las confirmaciones sucesivas con ruido débilmente correlacionado.
Comparar la variabilidad estable y la respuesta a inversiones con ruido no repetido y distintas duraciones.
Verificar la respuesta de la correlación estéreo a cambios de polaridad con distintas duraciones en ambas tasas.
Comparar la correlación estéreo en intervalos temporales a ambas tasas e indicar el redondeo a ventanas completas.
Exponer las frecuencias analizadas y la duración de ventana de la correlación estéreo en ambas tasas y verificar la correspondencia.
Verificar la correlación estéreo local a 48 kHz con DFT directa y conservar los resultados a 44,1 kHz.
Verificar la correlación móvil con bloques estéreo variables, saltos y colas incompletas.
Verificar la correlación estéreo agregada entre ventanas con cambios de nivel, polaridad y canales en silencio.
Comparar la potencia retenida en mono con ruido compartido, independiente e invertido a igual potencia.
Verificar la potencia retenida en mono con ganancias desiguales, ruido de fondo y bandas casi silenciosas.
Medir el ruido local Mid/Side con retardos entre canales y comprobar la cancelación por banda.
Comparar el ruido local Mid/Side y L/R con señales correlacionadas e invertidas y verificar la normalización de potencia.
Verificar estimaciones de ruido estéreo independientes con niveles distintos, silencio y saltos.
Comparar estimaciones causales con bloques variables y verificar posiciones tras reinicios y colas sin procesar.
Medir el tiempo de respuesta del suavizado causal ante subidas y bajadas de ruido y su variación en régimen estable.

Para futuras vistas de complementos se reutilizará el análisis DSP. La propuesta en `examples/sdk/audio-analysis/display-data.md` distingue datos disponibles y pendientes y estudia la entrega segura al anfitrión. No añade interfaz gráfica ni API y continúa el trabajo de análisis.

Prever solicitudes de solo lectura desde dispositivos y herramientas de LLM mediante un anfitrión que comprueba permisos. Ejecutar DSP local y devolver resultados limitados. Separar propuestas y aplicación aprobada. Conexión sin implementar.

<a id="オーディオ解析の分類と開発順の根拠"></a>
### Orden y evidencia del análisis de audio

Fuente y tiempo. Compartir la validación PCM, el canal, los intervalos y los hashes. Reutilizar la caché solo si coinciden muestras y ajustes. Conservar el original por separado.

Mediciones. Pico, valor eficaz y espectro complejo sirven para instrumentos, efectos y medidores. Desarrollar correlación estéreo, sonoridad y transitorios con ventanas sincronizadas. Verificar nivel y fase con señales independientes.

Regiones y reparación. Compartir actividad y espectros de referencia para letras, navegación y ruido. Una diferencia de banda no identifica zumbidos ni clics. Medir falsos positivos en respiraciones, percusión y consonantes suaves.

Música y lenguaje avanzan en paralelo. Ampliar tono y notas a vibrato, pulso y acordes. Crear letras temporizadas con voces aisladas. Medir errores de caracteres, líneas omitidas y errores de límites en canto revisado. El habla no valida el canto.

Separar cuando se necesiten fuentes aisladas. HPSS estima componentes armónicos y percusivos. El acompañamiento puede ocultar las pausas. Comparar la misma voz aislada, mezclada y separada para medir fugas y errores de reconocimiento.

Revisión y partitura. Conservar posiciones y líneas repetidas. El ejemplo Core vincula una sílaba con dos notas. Exigir una correspondencia temporal explícita y sílabas revisadas. Probar repeticiones, cambios de tempo y melismas antes de guardar.

<a id="portable-dspを独立して開発配布する"></a>
## Desarrollo y distribución independientes de Portable DSP

Portable DSP es un componente a largo plazo del SDK de OSTF para DAW, aplicaciones de audio independientes, plug-ins, análisis, procesamiento en tiempo real y sin conexión, experimentación y procesamiento asistido por IA. El objetivo se cumple cuando desarrolladores ajenos a OSTF pueden obtener una distribución independiente, crear efectos e instrumentos en C++ y distribuirlos.

```mermaid
flowchart RL
    Apps[Standalone apps] --> API[Public developer API]
    Hosts[VST3 / CLAP / AU] --> Adapters[Optional format adapters]
    Adapters --> API
    Studio[OSTF Studio] --> Integration[OSTF document integration]
    Integration --> API
    Documents[Portable DSP graph specification] --> Integration
    API --> Runtime[Host-independent runtime]
    Runtime --> Algorithms[DSP algorithms]
```

| Capa | Contrato de la capa |
| --- | --- |
| Especificación | Define grafos, primitivas, unidades, conexiones y restricciones numéricas. Los grafos OSTF publicados contienen referencias a Score y Production. El entorno independiente puede funcionar sin estos documentos. El formato de almacenamiento de grafos de propósito general se diseñará por separado. |
| Entorno de ejecución | Gestiona los búferes, la preparación, el reinicio y el estado de procesamiento. Documenta dónde se puede asignar memoria durante la preparación y qué restricciones se aplican a la llamada de procesamiento. |
| Algoritmos | Mantén los filtros, retardos y osciladores independientes del anfitrión. Verifica la tolerancia numérica, frecuencia de muestreo, estado, latencia y cola de cada algoritmo. |
| API pública de C++ | Explora un ciclo de procesamiento común para efectos e instrumentos. El contrato podría incluir búferes, ID y unidades de parámetros estables, eventos con desplazamiento en muestras y versiones y migración del estado de preajustes. |
| Adaptadores de plug-ins | Adapta los buses, eventos, guardado de estado por el anfitrión y orden de llamadas de VST3, CLAP, AU y otros formatos a la API común. Mantén los SDK y compilaciones específicos en los adaptadores. |
| Integración con OSTF | El anfitrión resuelve los grafos, recursos y automatización del proyecto y los pasa a la API pública. OSTF Studio actúa como consumidor e implementación de referencia. |

La primera implementación entregó una biblioteca C++17 compilable por separado, ganancia fija en el mismo búfer y una aplicación autónoma enlazada con la biblioteca instalada. La vista previa ya incluye preparación y reinicio para procesamiento con estado, retardos, filtros y una ABI de C opcional. El instrumento sinusoidal independiente y los ejemplos opcionales de CLAP muestran cómo conectar un anfitrión. Verifica la compatibilidad y el rendimiento en tiempo real en cada anfitrión de destino antes de anunciar la compatibilidad.

Studio y los desarrolladores externos pueden aportar algoritmos con licencias claras, entradas de prueba independientes y tolerancias mediante el mismo proceso. Antes de migrar un proceso de Studio, captura audio con preajustes, automatización y distintas divisiones en bloques. Compara los resultados antes y después. Incluye el aviso MIT del código compartido en la distribución y comprueba por separado las condiciones de los recursos importados y los SDK externos. La ABI de C++ puede cambiar durante la vista previa. La versión estable definirá la compatibilidad y el proceso de cambios. [Compilación independiente y API de C++](../sdk/portable-dsp/README.md)

<a id="aiへの接続切断"></a>
## Conexión y desconexión de IA

[Borrador de conexión con IA](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) sirvió para probar la recuperación, consulta de estado y cancelación con el proveedor de referencia SQLite. Si se pierde una respuesta justo después de guardar una cancelación, ambos SDK pueden confirmar su aceptación consultando el estado tras reconectarse. Las pruebas con servicios y DAW reales dependen de sus integraciones.

<a id="daw拡張機能のostf連携"></a>
## Integración de OSTF para extensiones de DAW

[Archivos externos y sesiones compartidas en una DAW sin OSTF](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) sirvió para implementar y verificar el guardado atómico en SQLite con registros de operación, consultas entre lenguajes y la recuperación tras detenerse el coordinador. Vuelve luego a las pruebas nativas de lectura y sincronización y verifica que, tras sustituir un permiso de lectura, el cliente descarte las vistas obtenidas con la suscripción anterior. Comprueba el reemplazo condicional de archivos para cada destino.

[Borrador de interoperabilidad](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) define la revisión 1 del perfil de lectura y sincronización probado con ejemplos de instrumento vocal y efecto en el mismo proceso. Después, prueba en VST3 el alcance de permisos, las respuestas obsoletas y la caducidad de suscripciones, y determina qué funciones puede exponer M4L. Comprueba por conexión la sincronización de la reproducción, el guardado y Deshacer de propuestas.

<a id="フリーズの保存往復"></a>
## Congelar, guardar y reabrir

[Especificación de congelación de pistas](../spec/6.0/TRACK_FREEZE_DRAFT.md) sirvió para comprobar la creación de candidatos de guardado, el guardado condicional, la reapertura y Deshacer en el anfitrión de referencia, y la selección de audio en una sola región. Para MIDI, la prueba generó PCM con un instrumento de prueba y un efecto de inserción, y midió la conmutación en la congelación y los envíos pre y posfader. [Verificar el estado guardado y el audio](../examples/sdk/track-freeze/README.md#check-a-daw-capture) cubre MIDI y una región de audio. Después, captura y compara el guardado y la salida de audio de ambos mediante un adaptador de DAW. Decide la vinculación de versiones tras verificar el ciclo completo en un anfitrión real.

Antes de preparar el guardado, inspecciona los fotogramas de origen y los fundidos de la región de audio original. En WAVE PCM entero compatible con el SDK, compara el número real de fotogramas, la frecuencia de muestreo y los canales con los metadatos guardados. Comprueba el grafo de Portable DSP y los recursos, y actualiza las referencias hash a Production de los candidatos de congelación y descongelación. Comprueba los recursos que se incorporan durante la reproducción mediante automatización de activación o bypass. En el anfitrión de referencia, comprobamos los cambios de fader, el rechazo de cambios en el dispositivo original y la descongelación y edición en un guardado seguido de Deshacer. [Punto de entrada para el adaptador de DAW independiente](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter) permite capturar y comparar el resultado de las mismas operaciones. Después, usa un adaptador de DAW compatible para capturar las salidas MIDI y de audio.

[Sustituir audio congelado con un nuevo renderizado](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render) sustituye el registro de la pista seleccionada y conserva el WAV anterior. [El anfitrión de referencia](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it) reprodujo un conflicto de guardado condicional, seleccionó el nuevo WAV al reabrir y confirmó que Deshacer y Rehacer restauraron exactamente los ZIP respectivos. [Capturar el renderizado de reemplazo](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render) también permite verificar estas observaciones. El siguiente paso es obtener la salida de un adaptador de DAW compatible.

[Descongelar todas las pistas](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save) comprueba todos los destinos y los descongela en un único candidato. [El anfitrión de referencia](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it) confirmó que un solo guardado descongeló ambas pistas y que Deshacer y Rehacer restauraron exactamente sus archivos ZIP respectivos. [Capturar la descongelación de todas las pistas](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze) también permite comprobar los conflictos de guardado y las señales de las dos pistas. Decide la vinculación de versiones después de comparar las salidas de una DAW real.

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## Diagramas de MIDI, notación y plugins

Seis diagramas cubren MIDI 2.0, expresión, DAWproject, MusicXML, signos y estado de plugins. La propuesta conserva los signos y documenta las decisiones de reproducción.

Comprobamos tres tipos de símbolos en una muestra de MusicXML 4.0 y probamos el guardado condicional de Core independiente y de OSTFP con enrutamiento estático en ambos SDK. Python y JavaScript coincidieron en los conflictos de guardado, la reaplicación, Deshacer y Rehacer para una o varias grabaciones. La prueba de DAW permite verificar audio a 12 y 48 kHz junto con el ZIP guardado, el historial y el registro de aceptación. Las pruebas del SDK en develop comparan seis diagnósticos JSON. La prueba a 48 kHz queda pendiente de la salida de una DAW independiente. [Guía de diagnóstico para DAW en cuatro idiomas](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)

[Diseño de conversión y reproducción](../../../guides/es/score.md#format-exchange)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## Situar un límite de audio con el tempo guardado

Para alinear la onda con la versión guardada, pasa los bytes originales de Core a ostfElapsedSourceSampleFrames. A 480 ticks por negra, 120,1 BPM y 44 100 Hz, el primer tick dura exactamente 55125/1201 fotogramas de audio. En Rust, elapsed_sample_frames da la misma fracción. Si el editor C++ ya cambió el tempo en memoria, usa ostfElapsedSampleFrames con ese resumen para medir el valor editado.

<a id="選択区間の長さをオーディオのフレーム数で読む"></a>
## Medir una selección en tramas de audio

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

El resumen de C++ guarda el tempo como double y calcula la fracción exacta para ese valor. A 480 PPQ y 44100 Hz, un tick a 120.1 BPM da 64651283713228800/1408547695956241 con el resumen de C++ y 55125/1201 al leer los bytes originales en Rust. A 120 BPM ambos dan 735/16.

<a id="liteの曲を-ostfl-で保存する"></a>
## Guardar una canción Lite como .ostfl

En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## Medir una selección con la versión preliminar de Rust

La versión preliminar de Rust midió 1,44 segundos para dos pulsos a 62,5 y 125 BPM. En Windows pasaron 20 pruebas de biblioteca y se omitieron diez que requieren archivos de prueba externos.

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## Probar dos compases en 3/4

Ambos SDK instalados expandieron los dos compases ilustrados en 3/4 y recuperaron los mismos datos musicales. El informe de la CLI de Python coincidió con los bytes de entrada y salida. Nueve casos por implementación cubrieron claves duplicadas, redondeo, ID modificados, notas que sobrepasan la sección y las diferencias entre el idioma de la canción y el de la letra.

En las vistas previas nativas, comparar la duración en segundos de una selección del score. La referencia C++ cubre tres tempos y un intervalo vacío. En Rust comprobar los mismos intervalos, la falta de tempo inicial, los tempos desordenados y los límites numéricos.

<a id="曲を切り替えても変換元を特定する"></a>
## Conservar el URI de origen al cambiar de canción

Se probaron las cinco conversiones públicas de JavaScript y un rechazo de proyecto. Los URI se leyeron mediante getters heredados. Tras seleccionar otro archivo, cada informe conservó la selección inicial y la ruta del score dentro del proyecto.

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## Elegir la exportación según el archivo abierto

Antes de mostrar la opción de exportar, lee el perfil de capacidades del SDK instalado. Elige la oferta Core para un score independiente y la oferta OSTFP para un proyecto. Ambas tienen un alcance limitado. Comprueba la entrada seleccionada y el informe de conversión antes de compartir los acordes.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## Exportar cuatro acordes desde un proyecto que solo contiene el score

`projectOstfpToLite` · `project_ostfp_to_lite`

JavaScript y Python exportaron los cuatro acordes del score en music/rehearsal.ostf y registraron cada omisión autorizada. Las pruebas rechazaron omitir idiomas sin permiso, un ID de proyecto distinto y un documento adicional. Cada implementación calcula la huella sobre sus propios bytes de salida. Los tipos de TypeScript permiten consultar las omisiones del informe en modo estricto.

<a id="liteに書き出せないときに元の曲を残す"></a>
## Conservar la canción original si se rechaza la exportación Lite

Con permiso para omitir solo el subtítulo, ambos SDK anteriores devolvían la ruta de idiomas sin un informe de rechazo. Los SDK en desarrollo conservan en el informe la identidad del original, la política solicitada y el motivo restante. Pasaron tres pruebas específicas en JavaScript y tres en Python. Los cuatro manuales reutilizan la figura de esta progresión. El siguiente paso aplicará la proyección explícita a proyectos que contienen solo el score, conservando la identidad del paquete y la ruta exacta del miembro.

[OSTF Lite, secciones 9–10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/OSTF_LITE.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Conservar diferencias pequeñas en el RMS y preparar el candidato

Verifica el candidato SDK 0.11.0 desde el commit limpio. Coteja las identidades, capacidades, ambos ejemplos PCM y la auditoría bidireccional en los tres sistemas de CI. Inspecciona el ZIP fuente y sus sumas. Una vez fijado el candidato, continúa con una operación pendiente del plan.

[SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="24ビット録音と参照用pcmを比較する"></a>
## Comparar grabaciones de 24 bits con referencias PCM con signo

Dos formas de onda pueden parecer iguales aunque difieran en el bit menos significativo. Se prepara la comparación RIFF/WAVE de 24 bits con signo con una referencia de 16 bits, extremos positivos y negativos, un bloque mono de longitud impar y una ventana de cuadros. Se calculan el error máximo y el RMS a partir de amplitudes normalizadas. Una descripción de decodificador incompatible con la cabecera WAVE debe rechazarse.

[JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="sdk-0100候補版の配布物を検証する"></a>
## Verificación de los paquetes candidatos del SDK 0.10.0

Los metadatos identifican la versión candidata. Se instalarán el archivo npm y el wheel para comprobar las versiones y capacidades DSP, repetir la medición estéreo y abrir el ZIP del código con ejemplos, datos de prueba, manuales e índice de API. La referencia publicada es el SDK 0.6.0.

[SDK 0.10.0](releases/SDK-0.10.0.md)

<a id="固定設定のソフトサチュレーションを検証する"></a>
## Medir una curva de saturación suave estática

Usar una señal breve con silencio, amplitudes pequeñas y valores por encima del techo. Calcular las muestras de referencia independientemente de ambos SDK. Comprobar las dos ediciones DSP, el estéreo, la mezcla seca y procesada, los fotogramas completos en caso de error y el límite de error absoluto de tanh. La identidad de bytes requiere medir el entorno concreto.

[Portable DSP, secciones 5 y 8.3](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip) · `docs/PORTABLE_DSP.md`

<a id="sdk-090の検証範囲"></a>
## Alcance de la verificación del SDK 0.9.0

En cada plataforma de CI, los paquetes JavaScript y Python instalados deben renderizar el mismo ejemplo estéreo y producir los valores del gráfico. Comprueba las identidades de los paquetes npm y wheel y la inclusión del grafo, los vectores, los ejemplos, la figura y las guías traducidas en el ZIP de fuentes.

[SDK 0.9.0](releases/SDK-0.9.0.md) · [PCM](../../../guides/es/audio.md#hard-clip)

<a id="daybreakのスコアと録音を一緒に移行する"></a>
## Migrar Daybreak con su WAV

En desarrollo, JavaScript, TypeScript y Python pueden migrar un Core 5.4 independiente a Core 6.0 si reciben todos los archivos por ID. El anfitrión conserva las URI de los recursos.

[Daybreak](../../../OVERVIEW.es.md#edition-and-file-versions) · [JSON](../../../../sdk/fixtures/standalone-media-migration.json)

<a id="単体coreと録音の受け渡し"></a>
## Entregar un archivo Core junto con su grabación

Comparar los bytes elegidos por el anfitrión con el hash opcional y conservar la declaración al cambiar el título. Probar ambas bibliotecas con la misma grabación original y alternativa. A continuación, revisar la selección de un recurso entre varios por ID, los identificadores ausentes o duplicados y los contenidos sin hash.

[Daybreak](../../../OVERVIEW.es.md#standalone-media)

<a id="クリップに記録されたmidiメッセージを読む"></a>
## Leer los mensajes MIDI escritos en un clip

Leer seis tipos de mensajes de una pista y un clip. Comprobar en ambos SDK los valores de controlador, presión, programa y bend de 14 bits, anticipaciones, intervalos semiabiertos, canal y orden con un re4 sostenido.

[Core](../../../../examples/sdk/score-expression/hold-the-d.ostf) · [JSON](../../../../sdk/fixtures/core-midi-event-window.json)

<a id="sdk-070の開発範囲"></a>
## Alcance del SDK 0.7.0

Leer los fonemas temporizados de una voz y un clip guardados según los ticks de origen de Core. Conservar desplazamientos, referencias a unidades y notas, alfabetos y orden en un mismo tick. Verificar anticipaciones, límites, tiempos ausentes y referencias incorrectas en ambos lenguajes.

<a id="sdk-060公開後の開発計画"></a>
## Tras el SDK 0.6.0: fonemas escritos

Para la próxima versión, se estudiará la lectura de eventos fonéticos ya escritos para una unidad de letra. Primero se comprobarán los relojes y sus conversiones en la especificación. Ambos lenguajes compartirán ejemplos de límites, referencias ausentes y unidades sin fonemas. La inferencia y la síntesis quedarán para otra etapa.

[SDK 0.6.0](../../../releases/receipts/SDK-0.6.0.json)

<a id="sdk-060-の開発範囲"></a>
## Alcance de desarrollo del SDK 0.6.0

Leer notas y letra guardadas para una pista en ticks de origen. Conservar duraciones completas, grupos de varios a varios y notas sin letra. Reutilizar las comprobaciones de notas, referencias y límites y contrastar ambos lenguajes con un ejemplo y un diagrama. La pronunciación, la síntesis y el orden de visitas quedan para otra etapa.

<a id="sdk-050-公開後の次期開発"></a>
## SDK 0.5.0 Desarrollo posterior después de la publicación

El programa de canción utiliza el nombre para extraer lyrics y notes correspondientes de la zona de track y score especificada. Basado en los ejemplos de transmisión de letras existentes y los test de referencia, si un sonido se convierte en varios sonidos, se decide cómo devolver el ID original y el tiempo para la nota de la ventana, el sonido sin letras y la falta de referencia. El motor sintético se selecciona en el lado de la llamada. En TypeScript/JavaScript y Python se pueden obtener las mismas letras y voces con un puntual compartido y se añaden gráficos que muestran el lugar donde se canta. [Exemplos de transferencia existentes para el software de la canción](../../../guides/es/score.md) · [SDK 0.5.0 registro público](../../../releases/receipts/SDK-0.5.0.json)

<a id="sdk-050-の開発範囲"></a>
## Rango de desarrollo de SDK 0.5.0

Mantener la señal existente de la búsqueda de orden de juego y el track de Limited Visit. `fixed`y`silent` Tratar con ellos. La prioridad de la parte del plan es superior a la de los valores previstos. `unspecified` En este caso, veremos cómo se realiza cada pista. Necesitan una realización externa. `open` Los planos que incluyen traces no confirmados se diagnostican sin devolver resultados parciales. Sólo la segunda vez que se repite, el score permite descansar con la nota, comp, tiempo de juego, diagnóstico, diagrama y distribución instalada de ambos SDK. El estándar es OSTF 6.0.0.

<a id="sdk-040-公開後の次期開発"></a>
## SDK 0.4.0 Desarrollo posterior después de la publicación

Repita la misma barra y utiliza el puntuación para desgarrar el track acompañado por segunda vez, y combina las prioridades de la parte de track de Visit cuando está fija y desgarrada, el ID de nota original y el área de juego con Tipecrópico/JavaScript y Python. El diagnóstico de la parte abierta que requiere una entrada externa y las condiciones en que los resultados vuelven parcialmente también se determinan primero. Deja como ejemplo de retorno todas las imágenes fijas de track introducidas en SDK 0.4.0. [El registro público.](../../../releases/receipts/SDK-0.4.0.json)

<a id="sdk-040-の開発範囲"></a>
## Rango de desarrollo de SDK 0.4.0

Para el Plan de Desarrollo Limitado de Core 6.0.0, la nota de juego fija se ve en el intervalo medio abierto de Performance Tick. En el caso de que se adapte a Source Tick, portas reales, Visit ID y vuelva a visitar la misma zona, escriba en comp, selecciona sin sonido, secciones consecutivas y cortes de hardware con TypeScript / JavaScript y Python. El objetivo es un plan que utiliza valores fijos para todo el track. Las distintas formas de realización, reproducción en vivo, Clip Choices y procesamiento de voz se tratarán después de la siguiente fase. Mantener el estándar 6.0.0 y la API de Source Tick existente.

<a id="sdk-030-公開後の次期開発"></a>
## SDK 0.3.0 Desarrollo posterior después de la publicación

Desde Source Tick en el momento de la almacenamiento, se dirige a la nota que sigue la línea de juego de Limited Visit. Se juega dos veces la misma barra y sólo una Visit cambia el Comp con una puntuación común que determina primero la orden de salida, el ID de nota original, la posición de juego, el límite superior y las condiciones no compatibles. [0.3.0 El registro público](../../../releases/receipts/SDK-0.3.0.json)

<a id="sdk-030-の公開範囲"></a>
## Rango público de SDK 0.3.0

Para el estado de almacenamiento de Core 6.0.0, se ve la nota en el intervalo medio abierto de Source Tick y en cualquier track clip. Combinar la salida de comp en el empleo con los clip habituales, excepto las notas candidatas, no empleadas y inactivas. En ambos SDK, leer el mismo puntuación, el rango de selección y las entradas inusuales, así como la distribución y el dibujo instalados. Los cambios y las elecciones en vivo por parte de Performance Visit serán sujetos a la siguiente fase.

Generar una lista de miembros de los índices, argumentos y resultados de la declaración pública y verificar la conformidad con la declaración en la verificación de distribución de SDK.

<a id="sdk-020-公開後の次期開発"></a>
## SDK 0.2.0 Desarrollo posterior después de la publicación

Verificación de los paquetes 0.2.0[El registro público.](../../../releases/receipts/SDK-0.2.0.json)Ver el . En Core 6.0.0 se especifica el Take en track, clip y recopilación para determinar el rango de lectura de la nota. En primer lugar, se define el valor de puntuación y expectativas comunes, incluyendo sonido simultáneo, límite de clip y Take fuera de la recepción, y se verifica en ambos idiomas la inclusión, la zona y el límite superior de las notas objeto. Los objetos de las sesiones posteriores de procesamiento de voz, AI y distribuido se rastrearán en la tabla de respuesta SDK.

<a id="sdk-020-の対象と完了条件"></a>
## Objetivos y condiciones de cumplimiento de SDK 0.2.0

Añade API de lectura que muestra la melodía de Fixed Lite 1.0.0 en las zonas especificadas a TypeScript y Python. Utilizando el intervalo medio abierto de Source Tick (PPQ 960) para comprobar los límites de la sección, la pronunciación simultánea, el sonido, las entradas incorrectas y la retención de entradas en el caso común y ambos distribuidores. La norma 6.0.0 es un esquema heredado. La serie 19 y el estado actual de los contratos SDK se encargan de la tabla de respuesta. La próxima vez, vamos a considerar la valoración de varios track-clip y Take de Core.

Descargar los muestras que se pueden ejecutar en cada función, gráficos ligeros que se pueden reproducir desde la entrada y la salida, describir el uso en inglés y actualizar al mismo tiempo el índice de API. Si el gráfico no cambia con la modificación interna, la razón se deja en el registro de progreso.

**2026-11-30 horas**　OSTF 6.0.0 y SDK 0.1.0 fueron publicados oficialmente en GitHub Releases. 19 series de herencias, API público, esquemas y casos de uso, y el objeto de la emisión de npm-wheel pasó el examen de distribución de tres entornos.

**Canciones de la canción Timeline Format** 5.4 de los materiales fijacionales estándar, 6.0 texto y SDK de cada lenguaje en el mismo repositorio. El alcance de la implementación y los resultados de la ejecución se rastrean por operación.

<a id="1-開発の到達点"></a>
## 1 El punto de desarrollo

El primer resultado es "un SDK limitado que puede abrir, ver y almacenar contenido sin perder datos reales 5.4." Reflejo los problemas que se han producido desde la implementación en el diseño de 6.0. Los archivos existentes. `version` En un conjunto. `6.0.0` Los cambios no incluyen la transición.

Los rastros de estándares, el código SDK, el rango de respuesta y los registros de ejecución se actualizan paralelamente. Las áreas de estándar que no se cumplen con SDK explican hasta qué punto es posible mantener, entender, editar y ejecutar. Las funciones que requieren un motor inaccesible dividen la etapa en la que se establece el tipo y la estructura de almacenamiento y la etapa que se puede ejecutar.

<a id="2-進捗の正本"></a>
## 2 El progreso original

- [El estado.json](../../../../STATUS.json)Versiones actuales, etapas, estado de trabajo y no implementados.
- [Catálogo de funciones del SDK](../../../../sdk/features/README.es.md) . Estado, alcance de verificación, límites y evidencia por función.
- ['SDK_COVERAGE_PLAN.md'](SDK_COVERAGE_PLAN.md)• Plano de implementación de la API y el módulo. No hay declaración de capacidad real.
- `spec/6.0/`6.0 Drafto de diseño y compatibilidad y modificación.

`STATUS.json` Es un registro de estado de trabajo. No se interpreta como parte del perfil de implementación de OSTF o de un proyecto público. No mezclar las condiciones de cumplimiento del plan y las cosas que realmente se han logrado en la misma columna.

<a id="3-段階別の作業"></a>
## Etapa 3 - El trabajo diferente.

| Etapas | Resultados concretos. | La declaración de la decisión se extiende. |
|---|---|---|
| **M0 estándar de datos fija.** | 5.4 El archivo se encuentra en el mismo paquete y se comprende la relación original, versión y dependencia. Lea el historial de trabajo y cambios existentes. | Se puede identificar la versión de los documentos de esquema y estándares que se han referido a la implementación. |
| **M1 SDK que se puede almacenar** | En TypeScript/JavaScript y Python, se implementan las descargas, referencias, mantenimiento y escritura limitadas de 5.4 Core y OSTFP. | Se pueden explicar los objetos, límites, formas de mantenimiento y errores originales en la API pública. |
| **M2 Significado y Redacción Limitada** | Implementar la relación de referencia, unidad de tiempo, el rango de edición, la configuración del estado antes de la modificación, la actualización de los hash relacionados. | Se puede rechazar los cambios fuera del alcance de soporte y almacenar las ediciones permitidas de manera consistente. |
| **M3 Lite y pequeños ejemplos de uso** | Se realiza la implementación de las reglas de Lite y la reducción de los daños que explican. Hacer un pequeño CLI de uso. | No añade la quantificación, la producción y la interpretación del código de la canción en silencio, y muestra un rango de respuesta diferente. |
| **M4 Intercambio y producción de coordenadas** | Comenzando con la máquina de estado de cambio local, implementar gradualmente la adquisición parcial, la propuesta, la aplicación, la solicitud de producción y la entrega de candidatos. | Diferenciar los datos parciales, el estado total, el candidato de producción y el empleo, tratar el estado reciente y el reciente. |
| **M5 6.0 Configuración y transición de forma** | Decide adoptar las modificaciones necesarias que se han demostrado en la implementación y proporcionar el texto de estándares 6.0, el esquema, la transición de 5.x, la proyección a la versión anterior. | Se pueden rastrear las razones de los cambios, los efectos de la compatibilidad y el alcance de la implementación del SDK. |
| **M6 se integra con el uso.** | Establecer las fronteras de operaciones y interconexión que pueden ser compartidas en múltiples usos. Añadir el lenguaje y el motor de conversión. | Se explican las versiones de SDK, operaciones, formato objeto y el estado de ejecución real que dependen de su uso. |

La evaluación de M5 continúa a partir de M0. El orden de la tabla no significa que "no pienso en el 6.0 antes". Se divide el momento de publicar el formato de cable de 6.0 como compatible con el momento de inicio del diseño.

<a id="60とsdk-010の発行準備結果"></a>
### 6.0 y SDK 0.1.0 resultados de preparación para la publicación

| Objetivo | Contenido probado. |
|---|---|
| Normas y esquemas. | Combinado con la versión de Core 6.0.0 y Manifest 2.0.0, la herencia de la serie 19, el archivo original 5.4 estándar 89 y el esquema 18 de la versión de catálogo 7. |
| Compatibilidad y SDK | Para las entradas que se describen en la tabla de respuesta, los datos de conservación original, solución de activos, edición limitada, transición y proyección, y diagnóstico de operaciones no respondientes fueron consultados en ambos idiomas. |
| Introducción y regeneración. | Windows Server 2022, Ubuntu 24.04 y MacOS 15 han introducido una separación de 0.1.0 npm y wheel. La fuente ZIP coincidió con dos generaciones de la misma comisión. |
| extendido | C++ y Rust es una previsión. Los motores externos y DSP adicionales para los anfitriones generales, cualquier OSTF Tools en el producto real, se interactúan continuamente. |

Los hechos de los archivos y los hechos de los hechos.[Prepara el registro.](../../../../STATUS.json)El alcance y el método de verificación.[Política Pública](RELEASE_POLICY.ja.md#1-現在の状態)Y está. Los objetivos futuros incluyen DSP adicional, edición de audio avanzada, coordinación de motores externos y extensión de SDK nativos. [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

<a id="m0基準資料の固定"></a>
### M0: Figura de los datos estándar

En la ruta de repositorio, el código se ejecuta como sigue.

```text
python tools/bootstrap_baseline.py
```

En el medio ambiente se llama Python. `python3` Y `py` En el caso, se utilizan las cosas disponibles. El desarrollo primero `reference/ostf-5.4.0/` Y es. Esto es la implementación de los materiales de paquete y no la verificación de conformidad de las especificaciones o el examen de funcionamiento de SDK.

La primera vez que se lee, es la ruta. `AGENTS.md` y `START_HERE.ja.md`、`STATUS.json` y [Catálogo de funciones del SDK](../../../../sdk/features/README.es.md)La versión estándar. `docs/SPECIFICATION.md`、`docs/SDK_CONTRACT.md`、`docs/IMPLEMENTATION_PROFILES.md`、`docs/PACKAGE_AND_MIGRATION.md` Y es. Para obtener más información, visite el modelo de documento y esquema de funciones. No es necesario revisar todas las referencias en el tema desde el principio.

El ZIP original y el estándar 5.4 adoptado no se editan. Si se encuentra una duda, grabar el nombre de archivo, la sección, JSON Pointer y los ejemplos para distinguir la corrección en 6.0 y la compatibilidad en 5.4.

<a id="m1最初に実装する範囲"></a>
### M1: El alcance de la primera implementación

El orden de implementación es la propiedad de los tipos de datos comunes y las líneas de bajos, el tratamiento de entrada estricto de Core, la referencia del contenido del paquete, el mantenimiento y la escritura, la capacidad y la divulgación de la diagnosis. No es necesario hacer la misma configuración de clase interna en TypeScript y Python. Los resultados, las pérdidas y los fracasos son visibles desde el exterior.

| Objetivo | El comportamiento necesario en M1. |
|---|---|
| Propiedad de la entrada. | Los cambios en el bufer variable de la llamada no cambian la identidad de los proyectos abiertos o las solicitudes. |
| UTF-8 y JSON | Mantener la línea de trabajo original. Tratar de manera explícita las claves reproducidas, los números no limitados, el rango de valores de la forma objeto, etc. No se trata de la serie de reanudación de los objetos analizados con la línea de byte original. |
| Cuerpo 5.4 | La versión exacta y la estructura obligatoria. El significado necesario que no se entiende no se vuelve como una respuesta y no se apunta a leer. |
| OSTFP | Primera no compresión. `mimetype`El Manifiesto del segundo miembro, su versión, los miembros declarados y la respuesta de los datos reales. El contenido de los archivos iniciales está conforme a las normas. |
| El alcance de desarrollo | Establecer un límite superior y diagnóstico en el tamaño de la entrada, el número de miembros, la cantidad total de despliegue, la repetición del nombre, los pases fuera de la ruta, etc. El activo no funciona. |
| Mantener | Mantener archivos originales no modificados, extensiones desconocidas, activos inactivos, ID, fuentes de audio y plugins en un estado ininterrumpido. |
| Conservación | Diferencia entre la reestructuración original sin cambios y la reestructuración intencional. Cuando el nuevo ZIP o JSON cambia el trabajo real, utilice un nuevo hash. |
| Capacidad | `basic/read`、`preserve`、`write` y los que se registran en el No se publican todos los módulos de respuesta o todas las formas de edición. |

"Puede copiar el trabajo" y "Puede entender el significado de todos los elementos core" son diferentes habilidades. Aunque el original del paquete es posible, no se anuncia que pueda reproducir el sonido interno. Si el SDK puede escribir un nuevo Minimal Core, se crea una estructura efectiva real, que incluye la colección obligatoria, las unidades de tiempo y el ID. No se sustituye por escrituras no implementadas con JSON vacío o banderas de éxito.

El ejemplo de uso de M1 es hasta que se abre el archivo de entrada, se muestra el activo que se llama, se configure y se conserva, y se almacena en otro punto de salida. No es necesario escribir el archivo original. En la etapa de almacenamiento de todo el paquete no implementado, se reportará el alcance completo de un solo core y luego se seguirá.

<a id="m2意味の検査と限定編集"></a>
### M2: Test de significado y edición limitada

El primer objeto de edición se limita a las pequeñas operaciones de un solo core que persigue el impacto del significado. Si cambia el ID, el tiempo, las notas y las letras de Core, resolverá los referencias y relojes que realmente afectan. Si cambia el core dentro del paquete, los enlaces como Production, Expression y DSP pueden ser actualizados. Si no se puede tratar con el propietario relacionado, la edición será devuelta como no respaldada.

Gestiona y divide el estado antes de los cambios, el estado después de los cambios, el Pointer JSON permitido, el rango de protección y los activos necesarios. Se divide el proceso de creación de propuestas y el proceso que refleja en un proyecto real. Si la canción existente ha cambiado después de la creación de una propuesta, se trata de una aplicación a la antigua.

Esta etapa de la edición local API no se llama la implementación completa de Eficient Exchange. En el caso de que se denomina la propuesta y las transacciones del protocolo, se aplican también las reglas sobre la unión de bajos, la transferencia de estado, la reexamen y la permanencia de su versión.

<a id="m3liteと変換"></a>
### M3: Lite y conversión

La implantación de Lite utiliza el PPQ, los valores estándar, la zona, el tiempo, el ID y las reglas de descuento que se establecen en la versión estándar. No se considera que la canción sea sintetizada por la existencia de lyrics, ni añade voces de ningún nombre de código.

Las abreviaturas se implementan como una función independiente y explican el espectro, el audio, el estado de producción y la extensión que no se pueden expresar. Sólo guardando el archivo original como anexo, no se informa de que la conversión fue sin pérdida. Las conversiones reales a MIDI, MusicXML, etc. determinan la dirección del objeto y el texto de respuesta para trabajar separadamente.

Tanto SDK como Converter se encargan de la implementación de Lite fija, el estrecho recorte de un solo core y un raper OSTFP, y la conversión para descuidar los metadatos de canciones especificados en un solo core. Los casos fiables de ambos lados, los informes de rechazo y la reimplantación al resultado original también se verifican en el paquete de aislamiento. El ID y los límites de la función de la conversión individual se describen en el Implementation Profile que se obtiene a través de la consulta de SDK. La información musical general y la conversión de los perjuicios de OSTFP son desafíos continuos.[El fuego y el alcance](../sdk/API_REFERENCE.md#describe-this-implementation)

<a id="m4交換生成連携"></a>
### M4: intercambio y producción de coordenadas

En primer lugar, implementar la solución de activos locales y la máquina de estado. Los contratos de servicios externos o modelos de AI no son condicionados para la configuración inicial. El cliente que trata el intercambio de datos y el motor que genera audio y notas son una implementación independiente.

En la versión estándar de las operaciones 13 en Efficient Exchange y en la versión de la generación 1.1 en Generation Exchange, las operaciones 10 son definidas. No se han realizado todas las operaciones de una vez, y se listan las operaciones y los caminos de estado correspondientes. A pesar de que la recepción del candidato está completa, no se considera que el proceso de contratación del anfitrión haya terminado.

<a id="m5m660の確定と利用先"></a>
### M5 y M6: 6.0 para determinar y utilizar.

Las modificaciones incluirán los ejemplos de documentos, esquemas y API que afectan, las diferencias entre el significado de 5.4, las razones de la adopción, la versión escrita y la pérdida de la conversión. No es necesario ampliar el problema que solo puede ser corregido por la corrección de SDK a un cambio de formato de 6.0.

Hasta que se determine la estructura oficial y la conexión de la versión de 6.0, el objeto de implementación del SDK se muestra como 5.4. Para probar el deslizamiento de 6.0, se utilizan identificación de desarrollo y límites claros que pueden ser distinguidos entre los datos publicados 5.4. No se distribuyen archivos con un 6.0 oficial como muestras.


<a id="m5の移行適合性"></a>
#### M5 Conformidad de transición.

Dejaremos los siguientes resultados en cada versión anterior. Los casos confirmados en el proyecto serán reexecutados para el esquema de la versión oficial del candidato y SDK distribuido.

| El caso | Verificar el resultado. | La evidencia en el proyecto |
|---|---|---|
| Transmisión a partir de OSTFP de 5.4 fija | Se ajusta a la versión y rol del objeto distribuido y puede recuperar el activo y el original del objeto conservado. Los documentos activos que no se encuentran en contacto devuelven el diagnóstico. | Especificaciones fiestas 03 a 05 y la transición de los casos generados, la verificación del hash y el historial |
| Publicado en OSTFP después de la transferencia | El ZIP antes de la transición en la restauración original es totalmente coherente. 5.4 La proyección de la situación actual refleja la edición y reporta el historial perdido en la proyección. | Exámenes independientes de registro, límite superior de lectura, recuperación original y proyección actual de ambos SDK |
| Versiones y roles contradictorios de OSTFP | Se puede negar si Manifest y Payout no coinciden y se puede distinguir de las versiones no compatibles. | Versión de roles, versión de declaración de historias, manifiesto de discrepancias de prueba |
| Traslado del proyecto 6.0 a la versión candidata. | Mantener el empleo anterior y aplicar los cambios que se adoptan. Verificar de forma independiente la recuperación y la proyección a las versiones antiguas. | Core `6.0.0`Manifiesto `2.0.0` La transformación de los candidatos se realizó en ambos SDKs. Se ha verificado la transición de candidatos, el restablecimiento original y la proyección a 5.4 con ejemplos fiables y configuraciones limitadas. La conexión y el identificador de la versión se utilizan en D6-101. |

La entrada en el proyecto. [Procedimiento de verificación del esquema de distribución.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md) Por favor vea.

<a id="m6任意のostf-tools相互運用"></a>
### M6: cualquier OSTF Tools interoperable

Se comparará la solicitud común para un parámetro expuesto con un backend simulado antes de conectar VST3, CLAP y AU en macOS. [Pruebas de referencia](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

[Propuesta de control de plug-ins multiformato](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) recoge el alcance de conformidad actual, las condiciones de cada formato, la interfaz de operación para IA y las pruebas de la implementación mínima.

[OSTF Tools Configuración de perfiles](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)Se trata de un criterio común de admisión. En SDK, se establece un procedimiento de referencia que conecta desde la elección a la verificación, la descarga y la re-codificación, y se verifica la misma herramienta con dos hostes independientes.

Los datos de desarrollo de los consoles DAW y OSTF Tools se encuentran en el mismo registro de pruebas de SDK, muestras y conformidad. [Guía de desarrollo para herramientas de desarrollo AI](AI_DEVELOPMENT_GUIDE.ja.md) En el caso de que se trate de un SDK para la distribución, se añaden los procedimientos con imágenes de obtención, instalación y ejecución de las muestras que se han realizado en esa versión.

OSTF SDK es un SDK de producción de música que se comparte en DAW, plugins, AI cooperation y aplicaciones web. Las prioridades se determinan por la necesidad de normas y la necesidad de operaciones musicales reutilizables. La implementación existente se refiere a la base de los casos de uso. La lectura, mantenimiento, verificación y transferencia de los estándares enteros, la coordinación de la AI, las sesiones distribuidas, el desarrollo de datos de audio y canción también se llevarán a cabo en paralelo.

| Funcionamiento actual. | que se trata de una API común. | El producto y el uso de los mismos. |
|---|---|---|
| Redacción de código y escala. | Harmony Contexto de obtención, evaluación de la propuesta de escala, adición y almacenamiento con el rango | Seleccionan el algoritmo, la audiencia y la configuración del editor. |
| La velocidad de la edición | Resolución de notas, valor original y corrección, velocity editar y guardar | Valores predeterminados para la producción de carbón, UI, pre-set y el cálculo del producto |
| Notas de división | Verificación entre las zonas de división, distribución de ID estable, actualización de referencias, almacenamiento | Generación de patrones de división de pronunciación, previsión, configuración del producto |
| herramientas OSTF | Negociación de capacidades, operaciones y objetos de edición, propuestas y límites de las transacciones | Adaptadores VST3, restauración de configuraciones de productos individuales y cualquier prueba de integración |

Los procedimientos de recepción de API, adaptador y recepción de productos son gestionados en el repositorio de cada producto. Las API públicas de SDK, las condiciones de uso, la verificación de distribución y las condiciones de lanzamiento inicial no dependen del producto. La adopción y la prioridad de las API se determinan en función de los contratos estándar y los requisitos comunes de interoperabilidad. Las especificaciones de implementación o interior de determinados productos no están incluidas en las condiciones de contratación. La nueva API define las operaciones compartidas y las condiciones de conformidad, y se verifica por entradas y hostes independientes. Si se adopta la solicitud de uso, se registran las I/O comunes y las condiciones de adecuación que se pueden repetir en otro uso. En la tabla de respuesta del SDK se describen las operaciones, versiones y ambientes de uso universal que han confirmado la implementación y la verificación. No se establecen API con nombre de producto, tablas de respuesta de unidades de producto o condiciones de lanzamiento.

Las nuevas operaciones priorizan la forma en que se añaden los ID de operación con versión y el contrato de pago en las propuestas comunes de transporte. Mantener el IID de descubrimiento existente y cada IID propuesto, los nuevos caminos comunes se unen con varios operativos diferentes y luego trasladan la zona de uso gradualmente.[Extensiones de OSTF Tools](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)


1. [OSTF Tools para la prueba.](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) Con la capacidad de negociación, edición y juego de los caminos, definir la compatibilidad y verificar el código de referencia no dependiente del producto.
2. Especificar los header de ABI y C++ que responden al IID de prueba de VST3 y verificar los hallazgos con VST3 para la misma prueba con el mínimo host.
3. Añadir la columna de voz y seleccionar las notas para conectar las propuestas de cambio de velocidad a la transacción de edición y verificar la separación del proyecto de confirmación, unndo, competencia. La cadena que se puede expresar en la Sesión de Producción.
4. Utilice herramientas que responden a hostes independientes y contratos públicos para verificar la conservación, re-codificación de los resultados de la edición y la restauración de la configuración de herramientas de OSTFP.

<a id="4-言語の優先順位"></a>
## Prioridad de la lengua.

El trabajo inicial se dirige a TypeScript / JavaScript y Python. Una vez implementada la función en una lengua, trasladar el mismo significado observable a la otra para permitir el uso de los casos comunes. No hay necesidad de crear una abstracción masiva para unificar la estructura interna de todas las lenguas.

C++ y Rust se ajustan gradualmente en función de la demanda de contratos comunes y los límites de I/O y el procesamiento de voz en tiempo real.

<a id="5-検証と記録"></a>
## 5 - Verificación y registro

En la preparación de este starter, no se lleva a cabo la construcción de SDK, pruebas, verificación de esquemas, procesamiento de voz y procesamiento de inteligencia artificial. Las muestras y las expectativas creadas no son resultados de prueba.

En el futuro, el código sigue las instrucciones del usuario de la sesión. Si la ejecución está permitida, se verifica el riesgo específico de descarga, mantenimiento, conversión y migración de estado relacionados con los cambios. Si no hay instrucciones para realizar la verificación, proceda a la implementación y el registro. `not-run` Dejaré que me quede. No se adoptarán operaciones que requieran una aprobación adicional repetida de la verificación ni operaciones que transcriban la no ejecución a un éxito.

Los casos recomendados incluyen el mantenimiento de datos desconocidos, la clave JSON duplicada, los cambios externos del bufer de entrada, los JSON serializados en orden separado, los ZIP recomprimidos, la falta de activos, las sugerencias antiguas después de la actualización, las letras protegidas y las notas, el almacenamiento fallido en el camino, las conversiones fuera de la gama de respuesta. No es necesario aumentar el número de pruebas para comprobar que solo existen nombres.

<a id="sdkの確認用コマンド"></a>
### Comando de verificación de SDK.

Las operaciones de contrato SDK 5.4 fija 17 tienen implementación limitada para las condiciones de entrada, salida y ejecución cada una. En el registro se registran los intervalos de verificación y los trabajos restantes de cada operación.[Con el contrato de SDK.](SDK_COVERAGE_PLAN.md)y[El alcance de la lectura mecánica.](../../../../sdk/SCOPE.json)

En la ruta de repositorio, vamos a hacer lo siguiente. La versión de la compilación y Python que se utiliza, el proceso de auditoría de la instalación aislada[Procedimiento de SDK](../sdk/README.md)Por favor vea.

```text
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run typecheck
npm --prefix sdk/typescript run build
npm --prefix sdk/typescript test
python -m unittest discover -s sdk/python/tests -p "test_*.py"
```

El test de TypeScript utiliza la salida construida. Recuerda los archivos de bloqueo generados durante la instalación de dependencia y no proporciona hash de dependencia y resultados de aprobación antes de la ejecución. Si el alcance de SDK se ha extendido, se añade el caso que corresponde a las modificaciones.

<a id="6-各作業の終了時"></a>
## 6. al final de cada trabajo.

Se registran los cambios, los estándares utilizados, el alcance que se puede implementar, el alcance que no se responde, la verificación realizada, la verificación no realizada y las siguientes tareas mínimas. Se informa de lo que se ha escrito el código y de lo que se ha actuado en el entorno objeto. Las decisiones de ejecución locales habituales continúan su trabajo y solo tratan las decisiones específicas importantes que no tienen un significado mutuo, con ejemplos y opciones.

<a id="7-参照元"></a>
## 7 – La referencia

Este plan se utilizará como objeto de ejecución después de la implementación de la versión estándar del mismo paquete.

- [OSTF 5.4 Contrato de SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [OSTF 5.4 Profiles de ejecución](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [OSTF 5.4 Pacto y Migración](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)
- [OSTF 5.4 Guía de ejemplo](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLES_GUIDE.md)

Si no se abre el enlace antes de la implantación de referencia, haga la implantación de M0. Este plan no modifica las normas de 5.4.
