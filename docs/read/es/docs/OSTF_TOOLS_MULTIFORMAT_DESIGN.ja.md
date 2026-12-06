<a id="ostf-toolsのマルチプラグイン操作設計"></a>
# Diseño de operaciones multiformato de OSTF Tools

[![English](../../../images/nav/lang-en.svg)](../../en/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![Español](../../../images/nav/lang-es.svg)](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)



**Propuesta de diseño.** La revisión parte de `8506af22` en `develop`. Las bases publicadas son `ostf-v6.0.0` y `sdk-v0.6.0`. Las observaciones proceden de implementaciones de referencia de la rama de desarrollo. El contrato de host común es una propuesta. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases)

<a id="1-現行実装"></a>
## 1. Implementación actual

| Área | Alcance actual |
| --- | --- |
| Descubrimiento y propuestas de edición | La cabecera C++ ofrece un IID VST3 común y transporte de propuestas. El host verifica selección y capacidades y controla las ediciones aceptadas y Undo. [Perfil de edición](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) |
| Lectura y comparación | TypeScript y Python analizan Parameter Catalog revisión 1: números, booleanos, opciones, rangos, unidades, ID semánticos con procedencia, valores actuales, permisos y revisiones de proyecto y catálogo. [Catálogo](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) |
| Operaciones nativas | Las pruebas Windows cotejan escritura inmediata, lectura, audio, Undo y pasos en bloque sobre las ganancias VST3 y CLAP expuestas. CLAP también prueba escrituras booleanas y de opciones. La evidencia cubre los módulos y operaciones probados. [Pruebas](../examples/sdk/tools-editing/README.md) |
| Persistencia y sincronización | Ambos SDK verifican reemplazar un punto escalonado en OSTFP. Un Tool VST3 activo propone cambios; se comprueban reenvío tras conflicto y actualización de dos Tools abiertos después de confirmar y deshacer. [Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) |
| IA y aplicaciones externas | Los adaptadores de referencia JSON local y MCP exponen cambios inmediatos, recibos, Undo y parte del render temporizado. La conexión, delegación y desconexión de IA tienen otro contrato. Elegir desde lenguaje natural parámetros que correspondan a la intención y conectarse a DAW independientes son propuestas. [Borrador AI](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) · [Referencia MCP](../../../../examples/sdk/tools-editing/parameter_mcp.py) |

En macOS se consultó y editó la ganancia del Apple Multichannel Mixer de AudioToolbox, se reaplicó a otra instancia y se deshizo. Las muestras sin conexión reaplicadas coincidieron con las editadas y Undo restauró el punto de partida. Cargar solo el estado nativo no recuperó la ganancia. DAW independientes, AU externos, AAX y la API general del host siguen sin comprobarse. El ABI VST3 Tool transporta propuestas; el host consulta parámetros de instrumentos y efectos con las API nativas. [Resultado macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

<a id="2-共通仕様とアダプターの境界"></a>
## 2. Límite entre contrato común y adaptadores

En la prueba AU, el punto guardado de 25 % correspondió a la muestra 375 y el mezclador lo aceptó. El PCM cambió por primera vez en la muestra 376 y coincidió con la salida al 25 % desde la 1536 hasta el final. La escritura inmediata y los pasos exactos se verifican por separado. [Resultado macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

```mermaid
flowchart LR
    Client["DAW UI / 外部アプリ / AI"] -->|"許可された照会・提案"| Core["OSTF Tools 共通契約<br/>カタログ・値・権限・結果"]
    Core --> Host["DAWホスト<br/>対象解決・確定・Undo"]
    Host --> V["VST3"]
    Host --> U["AU"]
    Host --> A["AAX<br/>利用条件の確認後"]
    Host --> C["CLAP"]
    Host --> D["Portable DSP<br/>明示的に選択した処理"]
```

El host resuelve una instancia cargada mediante IDs estables de pista y dispositivo. El cliente recibe los `projectId` e `instanceId` autorizados, pistas de identidad, operaciones y parámetros. Conserva los IDs de fabricante en espacios de nombres por formato. Nombre, etiqueta y orden de controles no identifican una instancia. Las direcciones compuestas y los ID de 64 bits se intercambian como cadenas opacas.

Los adaptadores de prueba VST3 y CLAP incluyen descripción, ID semántico y procedencia de la ganancia lineal en el mismo catálogo. El cliente consulta su vista autorizada y propone una edición con el ID y la unidad devueltos. Es un mapeo de prueba; un vocabulario común requiere diseño propio. [Reproducción nativa](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

El cliente suscrito puede leer diferencias del catálogo. El host compara parámetros visibles, valores y permisos con la vista anterior de la conexión. Detecta nombres nuevos de VST3 y CLAP aunque Project Sync conserve su revisión. El reemplazo o desconexión revoca el acceso anterior. [Prueba de reescaneo](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

| Datos del catálogo | Criterio |
| --- | --- |
| ID, nombre, descripción y semántica | Reutilizar revisión 1 y adjuntar procedencia semántica. Usar ID nativos para parámetros del fabricante. Añadir vocabulario para EQ, compresión, reverberación, retardo e instrumentos tras comprobar casos de uso. |
| Tipo, valor actual, rango, unidad y opciones | Usar números, booleanos e ID de opción estables. Calcular solo con unidades de correspondencia comprobada. Las cadenas de presentación se usan en la interfaz y no sirven para deducir valores ni unidades. |
| Conversión | Reutilizar la conversión lineal de revisión 1 donde proceda. El adaptador convierte y relee escalas logarítmicas, no lineales y enumeraciones. El resultado muestra valor observado y precisión. |
| Capacidades | Consultar por separado lectura, escritura inmediata, automatización guardada, operaciones temporizadas, modulación y restauración. Partir de los permisos y negociación existentes. Dar un contrato versionado aparte a propiedades como la granularidad si no caben en el catálogo estricto. |

<a id="共通契約をどこまで定めるか"></a>
### Qué pertenece al contrato común

| Capa | Responsabilidad compartida |
| --- | --- |
| OSTF Tools Core | Define catálogo, capacidades y versiones de operación, decisiones de propuestas y resultados de confirmación. Reutiliza la validación de TypeScript y Python. |
| Host | Controla destino, permisos del usuario y de la conexión, confirmación, Undo, guardado y orden de publicación de Project Sync. |
| Adaptador de formato | Maneja ID nativos, conversiones, límites, hilos, avisos, lectura y restauración. Calcula operaciones compatibles por instancia. |
| Conexión de cliente | La interfaz DAW, las aplicaciones y la IA usan las mismas operaciones de host. Tuberías locales y MCP son ejemplos de transporte. El transporte no implica acceso al plug-in. |

Los valores comunes incluyen tipo y unidad. `% wet`, `dB` y normalizado son dominios distintos. Expón los mandos del fabricante por ID original. Un ID semántico requiere documentación o mediciones del efecto y destino. Se pueden indicar ID y valor si la semántica no está confirmada. Lee otra vez el catálogo si cambian dominio, opciones o permisos. Conserva el estado nativo por la vía existente; enumerar valores públicos no restaura todo el estado.

<a id="3-各形式で見込める範囲と制約"></a>
## 3. Alcance y límites por formato

| Formato | Posible cobertura nativa | Condiciones del SDK y de implementación |
| --- | --- | --- |
| VST3 | `IEditController` expone ParamID, valores normalizados y de presentación, y banderas. Envía cambios en cola al procesador. Se comparten operaciones con metadatos y conversiones conocidos. Se probaron operaciones numéricas en Windows. | El SDK de Steinberg usa MIT a partir de 3.8 según la licencia citada. Verifica condiciones de la versión y marcas. El IID OSTF sigue vigente. [Parámetros y automatización](https://steinbergmedia.github.io/vst3_dev_portal/pages/Technical%2BDocumentation/Parameters%2BAutomation/Index.html) · [Licencia](https://steinbergmedia.github.io/vst3_dev_portal/pages/VST%2B3%2BLicensing/VST3%2BLicense) |
| CLAP | `clap.params` da ID, valor, rango y banderas. Usar eventos durante el proceso y `flush` cuando proceda fuera de él. `clap.state` permite guardar y restaurar estado. Reflejar reescaneos en la revisión del catálogo. | Las cabeceras oficiales usan MIT. Verifica extensiones, hilos y granularidad en ejecución. La sección 1 enumera las pruebas Windows. [Parámetros](https://github.com/free-audio/clap/blob/main/include/clap/ext/params.h) · [Estado](https://github.com/free-audio/clap/blob/main/include/clap/ext/state.h) · [Licencia](https://github.com/free-audio/clap/blob/main/LICENSE) |
| AU | AudioToolbox C controla la ganancia del mezclador estándar. Otra unidad AUv3 de referencia verificó ID de 64 bits en `AUAudioUnit.parameterTree`, edición inmediata y Undo, persistencia de `fullStateForDocument`, pasos y rampas sin conexión. Faltan AU externos y reconfiguración dinámica. | Usa macOS y el SDK macOS de Xcode. Apple ofrece un ejemplo de host iOS. Comprueba SO, generación AU, firma y distribución por separado. [Host de Apple](https://developer.apple.com/documentation/audiotoolbox/incorporating-audio-effects-and-instruments) · [Migración AUv3](https://developer.apple.com/documentation/audiotoolbox/migrating-your-audio-unit-host-to-the-auv3-api) · [Condiciones](https://developer.apple.com/support/terms/) |
| AAX | Evaluar parámetros públicos, avisos y restauración cuando Avid confirme una vía autorizada para hosts. Cargar, consultar y editar en un DAW independiente sigue sin soporte. | La revisión encontró un SDK para desarrollar plug-ins con registro y contrato comercial de aceptación electrónica. Las pruebas en Pro Tools Developer requieren licencia iLok y la distribución normal exige firma PACE. La página no acredita SDK ni autorización para hosts independientes. Consulta directamente a Avid. [AAX SDK](https://developer.avid.com/aax/) |

La documentación AUv3 describe extensiones para macOS, iOS y tvOS. Los resultados OSTF aquí cubren macOS. Consulta la matriz del Xcode elegido para el entorno de compilación y ejecución y los términos de Apple para distribución. El Pro Tools Scripting SDK de Avid tiene otro acuerdo y no acredita carga AAX desde un DAW independiente. [Plataformas AU](https://developer.apple.com/documentation/AudioUnit) · [Matriz Xcode](https://developer.apple.com/xcode/system-requirements/) · [Scripting SDK](https://developer.avid.com/scripting/)

<a id="4-ai外部アプリ共通の操作入口"></a>
## 4. Operaciones comunes para IA y aplicaciones externas

Los nombres siguientes ilustran operaciones del host. Las incorporaciones al SDK se deciden durante la implementación.

1. Usa `listInstances` para encontrar destinos autorizados de la canción y pistas. Consulta con `readCatalog` sus tipos, semántica y operaciones permitidas.
2. `previewChange` reutiliza `set-typed-plugin-parameter` y valida `projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before`, `after` y la unidad numérica. Separa el motivo mostrado de los datos. Rechaza una propuesta obsoleta si cambian los permisos o el destino.
3. `applyChange` recibe la propuesta confirmada en el host y comprueba permisos, revisiones y valor nativo justo antes de confirmar. El adaptador envía el valor al hilo de proceso. El alcance inicial es un cambio numérico inmediato. Tras releerlo correctamente, devuelve la revisión confirmada y el ID de Undo.
4. Devuelve códigos como `applied`, `unchanged`, `denied`, `unsupported`, `stale`, `invalid-value` y `native-failure`. Si no se puede recuperar o determinar el valor, señala el estado desconocido y vuelve a consultar la instancia. Coteja ID y entrada para evitar aplicar dos veces un reintento.
5. `undoChange` llama al Undo del host y comprueba la revisión y posibles ediciones manuales. El host verifica la recuperación de antemano y anuncia solo el alcance que puede restaurar exactamente.

Muestra en la confirmación la instancia, los valores anterior y propuesto, el motivo y el ID semántico. El host confirma por destino, vuelve a validar y devuelve el valor observado. Si se pierde la respuesta tras aplicar, consulta el recibo en la misma conexión. Si falla la lectura o restauración y queda un estado incierto, notifícalo, detén nuevas ediciones y reabre el destino. Empieza con un parámetro por propuesta; las transacciones de varios plug-ins son otra capacidad.

Para «reducir la reverberación», propone bajar de 30 % a 20 % si se identifican sin ambigüedad la instancia y el parámetro wet. Devuelve `unsupported` si falta significado o unidad; confirma el destino si hay varios. «Engordar el sinte» o «reforzar el ataque del bajo» también requieren una correspondencia comprobada. La conexión AI controla qué se envía al exterior. Leer y escribir tienen permisos separados.

<a id="別プロセスから即時変更を再現する"></a>
### Reproducir cambios inmediatos desde otro proceso

En la referencia de tubería JSON, cada línea UTF-8 es una solicitud. `describe` devuelve operaciones y esquemas. El host gestiona permisos por conexión, aprobación y llamadas nativas. Un host independiente puede empezar por este intercambio.

| Operación | Entrada del cliente | Resultado observado en el host |
| --- | --- | --- |
| `list-instances` / `read-catalog` | Solicitud de lista o `instanceId` de ella | Catálogo y valores actuales. Instancias sin autorización devuelven `null`. |
| `preview-change` | `instanceId` y propuesta tipada en cadena JSON | `checked` si coinciden destino y revisiones. La vista previa no escribe ni pide confirmación. |
| `apply-change` | Propuesta ya mostrada y `requestId` de reintento en la conexión | Tras aprobar y releer, devuelve `applied`, revisión y valor real. Un reintento idéntico no vuelve a aprobar ni escribir. |
| `read-change-receipt` | Mismos `instanceId` y `requestId` | Resultado confirmado de Apply o Undo. Otro destino devuelve `not-found`. |
| `undo-change` | `instanceId`, `projectRevision` confirmada y `requestId` propio de Undo | Coteja aprobación y revisión, devuelve valor original y nueva revisión. Si se perdió la respuesta, reenvía la revisión y el ID originales. Si otro destino carece de Undo válido, devuelve `no-undo`. |

En Windows, un cliente Python separado ejecutó la secuencia en VST3 y CLAP nativos. Cada destino recibió dos aprobaciones y escrituras, Apply y Undo, y recuperó su estado nativo. En AUv3 se compara el PCM de ambos dispositivos antes de aprobar y tras salir el cliente. Las direcciones de ganancia son cadenas decimales. [Prueba de tubería](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [PCM de AUv3](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

Si el cliente gestionado termina durante la confirmación, el host de referencia revoca la conexión y cierra el bucle sin escribir al proceso terminado. Las pruebas con VST3 y CLAP verificaron que no se genera un recibo ni cambia el estado nativo.

El verificador inicia otro host con `--host-adapter`. Un proyecto de pruebas con dos destinos comprueba catálogo, rechazo de destino erróneo, Apply, Undo y reintentos. Localiza la ganancia porcentual por `gain.linearMultiplier` o un ID público indicado. Coteja PCM y estado al guardar y restaurar a partir de observaciones del host. [Ejecución](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

El host de prueba JavaScript valida catálogo y propuestas con el SDK de TypeScript y gestiona revisiones, Undo y reintentos. Python envió cambios a dos dispositivos con ID públicos distintos. El host comparó PCM Float32 tras Apply y Undo y contó dos escrituras por dispositivo. Usa ganancia por software sin cargar DAW ni plug-ins nativos. [Host de prueba](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs)

El host guarda la revisión siguiente en JSON antes de contestar a Apply o Undo. Al reiniciar se reproducen la ganancia y el PCM guardados. Recibos e historial se limitan a la conexión y no se heredan. Si falla el guardado se conservan revisión y ganancia. Este contrato es del host de prueba; el almacenamiento del DAW se comprueba aparte. [Prueba de reinicio](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

El adaptador recibe `--checkpoint PATH` para guardar y acepta `--reopen`. El proyecto expone `lead` y `backing` al 75 % y 50 %. Lee ID de ganancia, proyecto y revisión del catálogo. Las entradas PCM son `[0.5, -0.25, 0.125, 0]` y `[-0.5, 0.125, 0, 0.25]`. El host informa cuatro muestras por dispositivo en líneas JSON con `OSTF_PCM ` en stderr, `phase` (`open`, `apply-change`, `undo-change`), `revision` y `pcm` indexado por ambos ID. Guardar sin directorio padre devuelve `checkpoint-failed`. El adaptador elige el formato.

Ambos dispositivos AUv3 usan `[0.5, -0.25, 0.125, -0.5]`. El adaptador guarda estados en OSTFP y SQLite. Cada reapertura inicia Project Sync con ID nuevo y revisión 1. La revisión de almacenamiento permanece. Una propuesta de la conexión anterior se rechaza por destino distinto. La prueba verifica que el fallo conserva el valor inicial y que Undo recupera el OSTFP exacto. [Adaptador AUv3](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py)

En Windows, VST3 y CLAP usan la misma ruta OSTFP. En la observación `--vst3-clap-fixture`, `pcm.lead` es VST3 mono y `pcm.backing` es CLAP izquierdo y derecho. Se conserva la comprobación de la primera muestra; `render-pcm` devuelve cuatro por canal. [Adaptador VST3 y CLAP](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

Con `--evidence` y `--host-build`, solo se escribe JSON nuevo tras superar todo. Registra cinco etapas, PCM, SHA-256 de ejecutable y entradas, y SHA-256 del guardado tras salir. El adaptador nativo comunica la identidad del OSTFP en SQLite con `OSTF_SAVED `. Se compara entre reapertura y Undo por separado del archivo SQLite. La evidencia omite contenidos y comandos. [Exportar evidencia](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Usa `--verify-evidence FILE` sin iniciar el host. Se reconstruyen cambios con el catálogo del informe y se cotejan las cinco etapas, revisiones, PCM e identidades OSTFP. Si tienes los originales, usa `--identify LABEL FILE` con la etiqueta registrada. Contrasta la procedencia con CI o el registro del host.

<a id="時刻を指定する操作の公開"></a>
### Exponer operaciones temporizadas

La tubería de referencia y MCP `describe` anuncian ediciones inmediatas tipadas. Hosts compatibles pueden guardar puntos escalonados. La rampa sin conexión de AUv3 se negocia aparte en un bloque del host. `automate` por sí solo no concede acceso al bloque ni soporte de rampas. [Contrato de rampas](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

Con tiempos habilitados, JSON `read-timed-offer` y MCP `ostf_read_timed_offer` devuelven operación, parámetro, bloque, frecuencia y fotogramas. Solo aparecen parámetros con lectura y automatización autorizadas. En la misma conexión, `preview-timed-render` y `render-timed` comprueban, confirman y ejecutan una vez sin conexión. Se rechazan otra conexión, un bloque vencido o permisos revocados al confirmar. La referencia devuelve un bloque PCM. Reproducción DAW y automatización persistida requieren integración y pruebas propias.

| Formato | Operación cotejada desde otro proceso MCP | Alcance verificado |
| --- | --- | --- |
| VST3 | Escalón | Windows, 48 kHz, cuatro fotogramas mono. Salida en 1 y 3 y ganancia retenida del 25 %. |
| CLAP | Escalón | Windows, 48 kHz, cuatro fotogramas estéreo. Ambos canales en 1 y 3 y ganancia retenida del 25 %. |
| AUv3 | Rampa lineal | macOS, 48 kHz, 512 fotogramas mono. PCM confirmado, rechazo de otra instancia y de repetición. |
| AAX | Sin implementar ni verificar | Avid lista por separado desarrollo de plug-ins y scripting de Pro Tools. La revisión no encontró documentación pública que establezca las condiciones para hosts independientes. |

[Prueba VST3 y CLAP](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [Resultado AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [SDK de Avid](https://developer.avid.com/audio/)

La respuesta MCP indica frecuencia, fotogramas, canales y orden PCM en `audioFormat`. El ejemplo CLAP devuelve `planar`: cuatro muestras del canal 0 y luego cuatro del 1. El host devuelve un error si la cantidad o los valores no encajan. [Contrato de respuesta PCM](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery)

La tubería limita la respuesta a menos de 128 KiB. Un segundo estéreo a 48 kHz devuelve un ID temporal, formato, longitud y SHA-256. La misma conexión lee tramos de hasta 16 KiB y verifica el hash reunido. Si se perdió la respuesta, recupera el ID con el bloque original. Se rechazan otra conexión e ID vencidos. Releer un tramo no repite el render. [Lectura y recuperación](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit)

<a id="5-portable-dspとの関係"></a>
## 5. Relación con Portable DSP

Portable DSP procesa audio de forma independiente. El host puede exponer sus nodos como destinos. Si falta el plug-in original, muestra audiciones, nodos candidatos, correspondencias y elementos no migrados. Aplica la alternativa solo si se elige. Conserva estado y referencias: nombres y unidades iguales no garantizan el mismo sonido. Los renders y el audio congelado pueden preservar el original. [Portable DSP independiente](../sdk/portable-dsp/README.md)

El host de referencia conecta la ganancia fija de la ABI C independiente. Otro proceso MCP en Windows renderizó 48 000 fotogramas estéreo a 48 kHz y verificó cambios en ambos canales desde 1 y 47 997. Tras cancelar la respuesta original recuperó el ID y cotejó el SHA-256 de 768 000 bytes intercalados. El adaptador separa el proceso en los escalones y emite el ID. La ganancia fija sigue disponible de forma independiente. [Prueba MCP](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Ganancia fija C ABI](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gain.py)

Los ejemplos independientes C++ `GainTimeline` y `GainSmoother` procesan rampas. El marco inicial de OSTF Tools usa la ganancia anterior, así que el host pasa el primer cambio un marco después. Una rampa de longitud 8 desde 508 interpola desde 509 en Portable DSP y alcanza el objetivo en 516. La prueba Windows MCP cotejó los 768 000 bytes estéreo tras cancelar la respuesta, incluso con otra rampa en el punto final. [Ejemplo independiente](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp)

La ABI C ofrece un manejador por flujo con `GainSmoother` de C++. Se crea con canales, ancho máximo de bloque y máximo de eventos. El audio usa memoria de eventos preasignada. La ABI utiliza las reglas de Portable DSP y el host traduce el marco inicial OSTF. Windows comprobó la ganancia fija en las dos versiones y los símbolos de rampa en la nueva. [Declaraciones de ABI C](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

<a id="6-移行実装順"></a>
## 6. Adopción y orden de implementación

La prueba común enumera dos instancias autorizadas, cambia la ganancia elegida a 25 % y ejecuta Undo. Los adaptadores mapean ID nativos y el cliente usa los públicos. Se rechaza la propuesta dirigida a otra instancia y el reintento devuelve el resultado confirmado. La secuencia se comparte entre VST3 y CLAP en Windows y AUv3 en macOS. [Reproducción](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Cliente común](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py)

| Fase | Alcance y comprobación |
| --- | --- |
| 1. Entrada mínima compartida | Reutilizar revisión 1 y propuestas tipadas para consulta, negociación, cambio inmediato, lectura y Undo. Probar las mismas peticiones TypeScript/Python en VST3 y CLAP de Windows. Cotejar ID ocultos, permisos ausentes, revisiones obsoletas, redondeo, ediciones manuales, reintento y Undo. Coste bajo a medio. Precisar el límite de callbacks compartidos. |
| 2. Compatibilidad | Mantener IID de VST3 Tool, revisiones de propuesta, automatización guardada y pruebas de Project Sync. El contrato no requiere migrar Core ni OSTFP. Si se puede guardar el estado nativo se usan los recursos de Production actuales. Catálogos y permisos son datos de ejecución. |
| 3. Ampliar cobertura | Verificar por separado opciones, booleanos, insertar y reemplazar puntos guardados, eventos de bloque y restauración. En macOS verificar enumeración, cambio, restauración y árbol de AU. Para AAX, decidir según las condiciones confirmadas por Avid. Coste medio a alto. |
| 4. Conexión externa | Diseñar un adaptador opcional para aplicaciones e IA con el mismo contrato de host. MCP y REST son opciones. Verificar autorización de proyecto y operación, confirmación, reintento y recuperación tras desconectar. Coste medio. |

La ganancia inmediata de fase 1 tiene una referencia. El siguiente paso es usar `--host-adapter` para repetir las peticiones en un proyecto de un DAW independiente. Compara lectura y PCM de ambos dispositivos, guardado, reinicio, Undo y reintento. Hace falta el adaptador y entorno del host. La fase 4 ya tiene MCP local y tubería JSON de referencia. Una conexión por red requiere verificar permisos, proyecto, revocación y efectos en cada punto de desconexión.

Registra por formato la combinación de adaptador y plug-in, SO, operación compatible, precisión de lectura, guardado y recarga, y alcance medido. Comparar el mismo plug-in en varios hosts y aplicar un procedimiento común a plug-ins distintos son pruebas de conformidad separadas.
