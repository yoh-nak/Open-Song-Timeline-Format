# Referencia de la ABI de C del SDK de OSTF

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[Referencia de API](../reference/README.es.md) · [Declaraciones en C](#c-abi)

La ABI de C define cómo una aplicación llama a una biblioteca compilada. Busca tu tarea en la tabla y selecciona la función para ver sus parámetros y el tipo de retorno.

- [Comprobar un proyecto OSTFP antes de abrirlo](#ostfp) · OSTFP (6)
- [Procesar o sintetizar audio](#portable-dsp) · Portable DSP (70)
- [Separar componentes armónicos y percusivos](#hpss) · HPSS (4)
- [Buscar métodos o aislar un tono guiado](#separation) · Separation (3)

## OSTFP

[`package_c.h`](../cpp/include/ostf/package_c.h) · [Ejemplo en C](../../examples/sdk/check_ostfp_package_c.c)

Comprueba que `ostf_package_c_abi_version()` devuelva 1 independientemente de DSP. En la comprobación previa, pasa NULL y capacidad cero para obtener el tamaño del JSON en bytes sin terminador. Reserva memoria y repite la llamada con las mismas entradas. Incluso con OK, revisa si hay problemas que impidan abrir el proyecto.

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`ostf_package_c_abi_version`](#ostf_package_c_abi_version) | Cargar el lector de proyectos | Obtienes la versión de ABI para compararla con la cabecera. |
| [`ostf_package_status_code_v1`](#ostf_package_status_code_v1) | Registrar un estado numérico | Obtienes el nombre del diagnóstico. |
| [`ostf_package_check_archive_sha256_v1`](#ostf_package_check_archive_sha256_v1) | Verificar el archivo antes de acceder a los recursos | Si cambió, devuelve OSTF_PACKAGE_C_STALE_ARTIFACT sin abrir el ZIP. |
| [`ostf_package_preflight_external_assets_v1`](#ostf_package_preflight_external_assets_v1) | Buscar grabaciones ausentes | El informe JSON indica problemas y recursos opcionales sin resolver, sin abrir URI. |
| [`ostf_package_preflight_opening_v1`](#ostf_package_preflight_opening_v1) | Elegir operaciones al abrir el proyecto | Ves qué operaciones están disponibles y un resumen si se puede leer la partitura. |
| [`ostf_package_preflight_reviewed_opening_v1`](#ostf_package_preflight_reviewed_opening_v1) | Reabrir el proyecto revisado | Si el hash difiere, se bloquea la apertura y el JSON registra SDK.STALE_ARTIFACT. |

## Portable DSP

[`c_api.h`](../portable-dsp/include/portable_dsp/c_api.h) · [Ejemplo en C](../portable-dsp/examples/c-api/main.c)

Comprueba que `portable_dsp_c_abi_version()` devuelva 1. Enumera los identificadores desde cero hasta NULL para detectar opciones como `offline-pitch-v1`. Serializa las llamadas a cada instancia y destrúyela tras el último bloque. Para aplicar ganancia a 512 fotogramas estéreo, indica 1024 muestras.

[Biblioteca y efectos sin conexión](#dsp-abi_version) · [Ganancia y distorsión](#dsp-process_gain) · [Retardo](#dsp-delay_create) · [Filtros y ecualización](#dsp-low_pass_create) · [Compresión](#dsp-compressor_preflight) · [Limitación de picos](#dsp-sample_peak_limiter_create) · [Instrumentos sinusoidales](#dsp-sine_voice_create)

<a id="dsp-abi_version"></a>
### Biblioteca y efectos sin conexión

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`portable_dsp_c_abi_version`](#portable_dsp_c_abi_version) | Cargar la biblioteca DSP | Obtienes su versión de ABI antes de procesar audio. |
| [`portable_dsp_c_capability_id`](#portable_dsp_c_capability_id) | Mostrar solo efectos disponibles | Cada índice da un ID de función. NULL marca el final. |
| [`portable_dsp_c_pitch_render`](#portable_dsp_c_pitch_render) | Afinar una frase monofónica sin conexión | La curva produce PCM16 mono con la duración original. |
| [`portable_dsp_c_reverb_inspect`](#portable_dsp_c_reverb_inspect) | Reservar espacio para la reverberación | Conoces la longitud de salida, la cola y la latencia en fotogramas. |
| [`portable_dsp_c_reverb_render`](#portable_dsp_c_reverb_render) | Añadir ambiente a una grabación | Escribe audio estéreo intercalado a 48 kHz con la reverberación elegida. |

<a id="dsp-process_gain"></a>
### Ganancia y distorsión

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`portable_dsp_c_process_gain`](#portable_dsp_c_process_gain) | Ajustar todo el clip con un factor fijo | Modifica las muestras en el mismo búfer. Con 0,5 la amplitud se reduce a la mitad. |
| [`portable_dsp_c_gain_smoother_create`](#portable_dsp_c_gain_smoother_create) | Aplicar un fundido · preparación | Prepara un suavizador de ganancia para varios bloques. |
| [`portable_dsp_c_gain_smoother_process`](#portable_dsp_c_gain_smoother_process) | Aplicar un fundido · audio intercalado | Cambia la ganancia gradualmente según los eventos. Modifica el búfer de entrada. |
| [`portable_dsp_c_gain_smoother_process_planar`](#portable_dsp_c_gain_smoother_process_planar) | Aplicar un fundido · canales separados | Cambia la ganancia gradualmente según los eventos. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_gain_smoother_reset`](#portable_dsp_c_gain_smoother_reset) | Interrumpir un fundido | El siguiente fotograma usa la ganancia indicada. |
| [`portable_dsp_c_gain_smoother_destroy`](#portable_dsp_c_gain_smoother_destroy) | Dejar de usar el suavizador de ganancia | Libera los recursos e invalida la instancia. |
| [`portable_dsp_c_process_hard_clip`](#portable_dsp_c_process_hard_clip) | Dar una distorsión dura a la batería | Recorta la señal amplificada en el límite y la mezcla con la original. |
| [`portable_dsp_c_process_tanh_saturation`](#portable_dsp_c_process_tanh_saturation) | Suavizar picos con saturación | Una curva tanh redondea los picos antes de mezclar con el original. |

<a id="dsp-delay_create"></a>
### Retardo

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`portable_dsp_c_delay_create`](#portable_dsp_c_delay_create) | Desplazar el audio en el tiempo · preparación | Prepara un retardo para varios bloques. |
| [`portable_dsp_c_delay_process`](#portable_dsp_c_delay_process) | Desplazar el audio en el tiempo · audio intercalado | Retrasa cada canal los fotogramas elegidos. Modifica el búfer de entrada. |
| [`portable_dsp_c_delay_process_planar`](#portable_dsp_c_delay_process_planar) | Desplazar el audio en el tiempo · canales separados | Retrasa cada canal los fotogramas elegidos. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_delay_reset`](#portable_dsp_c_delay_reset) | Reiniciar el retardo tras un salto | Borra el estado anterior y permite reutilizar la instancia. |
| [`portable_dsp_c_delay_destroy`](#portable_dsp_c_delay_destroy) | Dejar de usar el retardo | Libera los recursos e invalida la instancia. |

<a id="dsp-low_pass_create"></a>
### Filtros y ecualización

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`portable_dsp_c_low_pass_create`](#portable_dsp_c_low_pass_create) | Suavizar agudos estridentes · preparación | Prepara un filtro de paso bajo para varios bloques. |
| [`portable_dsp_c_low_pass_process`](#portable_dsp_c_low_pass_process) | Suavizar agudos estridentes · audio intercalado | Atenúa las frecuencias superiores al corte. Modifica el búfer de entrada. |
| [`portable_dsp_c_low_pass_process_planar`](#portable_dsp_c_low_pass_process_planar) | Suavizar agudos estridentes · canales separados | Atenúa las frecuencias superiores al corte. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_low_pass_set_cutoff`](#portable_dsp_c_low_pass_set_cutoff) | Cambiar el brillo durante la reproducción | El nuevo corte se aplica desde el siguiente fotograma sin borrar el historial. |
| [`portable_dsp_c_low_pass_reset`](#portable_dsp_c_low_pass_reset) | Reiniciar el filtro de paso bajo tras un salto | Borra el estado anterior y permite reutilizar la instancia. |
| [`portable_dsp_c_low_pass_destroy`](#portable_dsp_c_low_pass_destroy) | Dejar de usar el filtro de paso bajo | Libera los recursos e invalida la instancia. |
| [`portable_dsp_c_design_first_order_high_pass`](#portable_dsp_c_design_first_order_high_pass) | Reducir el ruido grave | Obtienes coeficientes para biquad_create sin modificar el audio. |
| [`portable_dsp_c_design_peaking_eq`](#portable_dsp_c_design_peaking_eq) | Realzar o atenuar una banda alrededor de una frecuencia | Obtienes coeficientes para biquad_create sin modificar el audio. |
| [`portable_dsp_c_design_notch`](#portable_dsp_c_design_notch) | Atenuar una resonancia estrecha | Obtienes coeficientes para biquad_create sin modificar el audio. |
| [`portable_dsp_c_design_band_pass`](#portable_dsp_c_design_band_pass) | Dejar pasar una banda de frecuencias | Obtienes coeficientes para biquad_create sin modificar el audio. |
| [`portable_dsp_c_design_low_shelf`](#portable_dsp_c_design_low_shelf) | Ajustar el conjunto de los graves | Obtienes coeficientes para biquad_create sin modificar el audio. |
| [`portable_dsp_c_design_high_shelf`](#portable_dsp_c_design_high_shelf) | Ajustar el conjunto de los agudos | Obtienes coeficientes para biquad_create sin modificar el audio. |
| [`portable_dsp_c_biquad_create`](#portable_dsp_c_biquad_create) | Aplicar los coeficientes de ecualización · preparación | Prepara un filtro biquad para varios bloques. |
| [`portable_dsp_c_biquad_process`](#portable_dsp_c_biquad_process) | Aplicar los coeficientes de ecualización · audio intercalado | Filtra cada canal con los coeficientes copiados. Modifica el búfer de entrada. |
| [`portable_dsp_c_biquad_process_planar`](#portable_dsp_c_biquad_process_planar) | Aplicar los coeficientes de ecualización · canales separados | Filtra cada canal con los coeficientes copiados. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_biquad_reset`](#portable_dsp_c_biquad_reset) | Reiniciar el filtro biquad tras un salto | Borra el estado anterior y permite reutilizar la instancia. |
| [`portable_dsp_c_biquad_destroy`](#portable_dsp_c_biquad_destroy) | Dejar de usar el filtro biquad | Libera los recursos e invalida la instancia. |
| [`portable_dsp_c_fir_create`](#portable_dsp_c_fir_create) | Aplicar una respuesta al impulso finita · preparación | Prepara un filtro FIR para varios bloques. |
| [`portable_dsp_c_fir_process`](#portable_dsp_c_fir_process) | Aplicar una respuesta al impulso finita · audio intercalado | Calcula la convolución de cada canal con los coeficientes dados. Modifica el búfer de entrada. |
| [`portable_dsp_c_fir_process_planar`](#portable_dsp_c_fir_process_planar) | Aplicar una respuesta al impulso finita · canales separados | Calcula la convolución de cada canal con los coeficientes dados. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_fir_reset`](#portable_dsp_c_fir_reset) | Reiniciar el filtro FIR tras un salto | Borra el estado anterior y permite reutilizar la instancia. |
| [`portable_dsp_c_fir_destroy`](#portable_dsp_c_fir_destroy) | Dejar de usar el filtro FIR | Libera los recursos e invalida la instancia. |

<a id="dsp-compressor_preflight"></a>
### Compresión

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`portable_dsp_c_compressor_preflight`](#portable_dsp_c_compressor_preflight) | Estimar la memoria del compresor | Indica los bytes de trabajo o el campo no válido sin crear el compresor. |
| [`portable_dsp_c_compressor_create`](#portable_dsp_c_compressor_create) | Equilibrar una toma vocal · preparación | Prepara un compresor para varios bloques. |
| [`portable_dsp_c_compressor_create_with_curve`](#portable_dsp_c_compressor_create_with_curve) | Automatizar la compresión dentro del bloque | Reserva espacio para max_events cambios de curva por bloque. |
| [`portable_dsp_c_compressor_process`](#portable_dsp_c_compressor_process) | Equilibrar una toma vocal · audio intercalado | Usa una envolvente común para atenuar los pasajes fuertes. Modifica el búfer de entrada. |
| [`portable_dsp_c_compressor_process_planar`](#portable_dsp_c_compressor_process_planar) | Equilibrar una toma vocal · canales separados | Usa una envolvente común para atenuar los pasajes fuertes. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_compressor_process_sidechain`](#portable_dsp_c_compressor_process_sidechain) | Atenuar el bajo con el bombo | Una señal externa controla la ganancia del audio intercalado. |
| [`portable_dsp_c_compressor_process_sidechain_planar`](#portable_dsp_c_compressor_process_sidechain_planar) | Atenuar una mezcla con canales separados | El detector controla una envolvente común a todos los canales. |
| [`portable_dsp_c_compressor_process_sidechain_curve_planar`](#portable_dsp_c_compressor_process_sidechain_curve_planar) | Sincronizar cambios de compresión con el pulso | Cada cambio de curva se aplica antes del fotograma indicado del bloque planar. |
| [`portable_dsp_c_compressor_reset`](#portable_dsp_c_compressor_reset) | Iniciar otra toma | Borra la envolvente y conserva la curva de compresión. |
| [`portable_dsp_c_compressor_destroy`](#portable_dsp_c_compressor_destroy) | Dejar de usar el compresor | Libera los recursos e invalida la instancia. |

<a id="dsp-sample_peak_limiter_create"></a>
### Limitación de picos

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`portable_dsp_c_sample_peak_limiter_create`](#portable_dsp_c_sample_peak_limiter_create) | Limitar los picos de las muestras · preparación | Prepara un limitador de picos de muestra sin anticipación para varios bloques. |
| [`portable_dsp_c_sample_peak_limiter_process`](#portable_dsp_c_sample_peak_limiter_process) | Limitar los picos de las muestras · audio intercalado | Reduce los picos con ganancia vinculada entre canales. Modifica el búfer de entrada. |
| [`portable_dsp_c_sample_peak_limiter_process_planar`](#portable_dsp_c_sample_peak_limiter_process_planar) | Limitar los picos de las muestras · canales separados | Reduce los picos con ganancia vinculada entre canales. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_sample_peak_limiter_reset`](#portable_dsp_c_sample_peak_limiter_reset) | Reiniciar el limitador de picos de muestra tras un salto | Borra el estado anterior y permite reutilizar la instancia. |
| [`portable_dsp_c_sample_peak_limiter_destroy`](#portable_dsp_c_sample_peak_limiter_destroy) | Dejar de usar el limitador de picos de muestra | Libera los recursos e invalida la instancia. |
| [`portable_dsp_c_sample_peak_limiter_max_lookahead_frames`](#portable_dsp_c_sample_peak_limiter_max_lookahead_frames) | Ajustar la anticipación a la memoria disponible | Obtienes el máximo de fotogramas. Cero indica que no cabe anticipación. |
| [`portable_dsp_c_sample_peak_limiter_create_lookahead`](#portable_dsp_c_sample_peak_limiter_create_lookahead) | Anticipar picos antes de la salida | Prepara un limitador con el retardo solicitado dentro del presupuesto de memoria. |
| [`portable_dsp_c_sample_peak_limiter_latency_frames`](#portable_dsp_c_sample_peak_limiter_latency_frames) | Alinear la pista limitada con las demás | Obtienes el retardo en fotogramas para compensarlo. |
| [`portable_dsp_c_sample_peak_limiter_drain`](#portable_dsp_c_sample_peak_limiter_drain) | Completar una exportación con anticipación | Recuperas audio intercalado pendiente y el número de fotogramas escritos. |
| [`portable_dsp_c_sample_peak_limiter_drain_planar`](#portable_dsp_c_sample_peak_limiter_drain_planar) | Conservar el final de cada canal | Escribe las muestras pendientes por canal e indica los fotogramas escritos. |

<a id="dsp-sine_voice_create"></a>
### Instrumentos sinusoidales

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`portable_dsp_c_sine_voice_create`](#portable_dsp_c_sine_voice_create) | Tocar una melodía monofónica · preparación | Prepara un oscilador sinusoidal monofónico para varios bloques. |
| [`portable_dsp_c_sine_voice_render`](#portable_dsp_c_sine_voice_render) | Tocar una melodía monofónica · audio intercalado | Escribe una onda sinusoidal según los eventos de nota. Sobrescribe el búfer de salida. |
| [`portable_dsp_c_sine_voice_render_planar`](#portable_dsp_c_sine_voice_render_planar) | Tocar una melodía monofónica · canales separados | Escribe una onda sinusoidal según los eventos de nota. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_sine_voice_reset`](#portable_dsp_c_sine_voice_reset) | Reiniciar el oscilador sinusoidal monofónico tras un salto | Borra el estado anterior y permite reutilizar la instancia. |
| [`portable_dsp_c_sine_voice_destroy`](#portable_dsp_c_sine_voice_destroy) | Dejar de usar el oscilador sinusoidal monofónico | Libera los recursos e invalida la instancia. |
| [`portable_dsp_c_sine_voice_pool_create`](#portable_dsp_c_sine_voice_pool_create) | Tocar acordes · preparación | Prepara un banco de voces sinusoidales para varios bloques. |
| [`portable_dsp_c_sine_voice_pool_render`](#portable_dsp_c_sine_voice_pool_render) | Tocar acordes · audio intercalado | Mezcla voces simultáneas hasta el límite preparado. Sobrescribe el búfer de salida. |
| [`portable_dsp_c_sine_voice_pool_render_planar`](#portable_dsp_c_sine_voice_pool_render_planar) | Tocar acordes · canales separados | Mezcla voces simultáneas hasta el límite preparado. Cada canal tiene su propio búfer de salida. |
| [`portable_dsp_c_sine_voice_pool_reset`](#portable_dsp_c_sine_voice_pool_reset) | Reiniciar el banco de voces sinusoidales tras un salto | Borra el estado anterior y permite reutilizar la instancia. |
| [`portable_dsp_c_sine_voice_pool_destroy`](#portable_dsp_c_sine_voice_pool_destroy) | Dejar de usar el banco de voces sinusoidales | Libera los recursos e invalida la instancia. |

## HPSS

[`ostf_hpss.h`](../source-separation/include/ostf_hpss.h) · [Ejemplo en C](../source-separation/examples/installed-c/main.c)

Solo para procesamiento fuera de línea. Usa tres búferes intercalados sin solapamiento, cada uno de fotogramas × canales valores float. La entrada debe ser finita y estar en [−1, 1]. Si falla el procesamiento por bloques, descarta la salida parcial aunque written_frames sea positivo.

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`ostf_hpss_v1`](#ostf_hpss_v1) | Separar una grabación corta en memoria | Obtienes componentes armónicos y percusivos con la longitud original. |
| [`ostf_separation_method_v1`](#ostf_separation_method_v1) | Enumerar métodos de separación | Obtienes un nombre por índice hasta NULL. |
| [`ostf_separation_role_v1`](#ostf_separation_role_v1) | Etiquetar las pistas de salida | Obtienes el nombre de la función de cada salida o NULL si no existe. |
| [`ostf_hpss_blocks_v1`](#ostf_hpss_blocks_v1) | Separar una grabación larga por bloques | La función de escritura recibe ambos componentes y se cuentan los fotogramas aceptados. |

## Separation

[`ostf_separation.h`](../source-separation/include/ostf_separation.h) · [Ejemplo en C](../source-separation/examples/installed-c/pitch.c)

Consulta cada capacidad desde cero hasta NULL. Los metadatos pertenecen a la biblioteca. Los componentes armónicos y percusivos no identifican instrumentos individuales. Mantén la guía de tono intacta durante la llamada. Fuera de los intervalos, la señal objetivo queda en silencio y el residuo conserva la entrada.

| Función de C | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [`ostf_separation_query_v1`](#ostf_separation_query_v1) | Elegir un método según la salida deseada | Consultas la versión, los datos del modelo y las funciones de las salidas. |
| [`ostf_separation_run_v1`](#ostf_separation_run_v1) | Separar un fragmento sin conexión | Recibes salidas sincronizadas por función. Consérvalas solo si el estado es cero. |
| [`ostf_separation_run_pitch_v1`](#ostf_separation_run_pitch_v1) | Seguir una melodía con frecuencias conocidas | Obtienes la señal guiada por tono y el residuo alineados con la entrada. |

<a id="c-abi"></a>
## Declaraciones en C

Elige una tarea para consultar las firmas en C. Cada nombre enlaza con su declaración. Consulta los tipos, las convenciones de llamada y los códigos de estado en la cabecera correspondiente. Esta lista refleja la rama de desarrollo. Comprueba los símbolos de la versión instalada. Texto con asistencia automática.

### `ostf_package_c_abi_version`

Cargar el lector de proyectos — Obtienes la versión de ABI para compararla con la cabecera.

```c
OSTF_PACKAGE_C_API uint32_t OSTF_PACKAGE_C_CALL ostf_package_c_abi_version(void);
```

[`package_c.h L58`](../cpp/include/ostf/package_c.h#L58) · [↑ OSTFP](#ostfp)

### `ostf_package_status_code_v1`

Registrar un estado numérico — Obtienes el nombre del diagnóstico.

```c
OSTF_PACKAGE_C_API const char* OSTF_PACKAGE_C_CALL ostf_package_status_code_v1(int32_t status);
```

[`package_c.h L61`](../cpp/include/ostf/package_c.h#L61) · [↑ OSTFP](#ostfp)

### `ostf_package_check_archive_sha256_v1`

Verificar el archivo antes de acceder a los recursos — Si cambió, devuelve OSTF_PACKAGE_C_STALE_ARTIFACT sin abrir el ZIP.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_check_archive_sha256_v1(
    const uint8_t* archive, uint64_t archive_size, uint64_t max_archive_bytes,
    const char* expected_sha256, uint64_t expected_size);
```

[`package_c.h L69`](../cpp/include/ostf/package_c.h#L69) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_external_assets_v1`

Buscar grabaciones ausentes — El informe JSON indica problemas y recursos opcionales sin resolver, sin abrir URI.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_external_assets_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L85`](../cpp/include/ostf/package_c.h#L85) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_opening_v1`

Elegir operaciones al abrir el proyecto — Ves qué operaciones están disponibles y un resumen si se puede leer la partitura.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L104`](../cpp/include/ostf/package_c.h#L104) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_reviewed_opening_v1`

Reabrir el proyecto revisado — Si el hash difiere, se bloquea la apertura y el JSON registra SDK.STALE_ARTIFACT.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_reviewed_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, const char* expected_sha256, uint64_t expected_size,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size);
```

[`package_c.h L115`](../cpp/include/ostf/package_c.h#L115) · [↑ OSTFP](#ostfp)

### `portable_dsp_c_abi_version`

Cargar la biblioteca DSP — Obtienes su versión de ABI antes de procesar audio.

```c
PORTABLE_DSP_C_API uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void);
```

[`c_api.h L41`](../portable-dsp/include/portable_dsp/c_api.h#L41) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_capability_id`

Mostrar solo efectos disponibles — Cada índice da un ID de función. NULL marca el final.

```c
PORTABLE_DSP_C_API const char* PORTABLE_DSP_C_CALL portable_dsp_c_capability_id(size_t index);
```

[`c_api.h L64`](../portable-dsp/include/portable_dsp/c_api.h#L64) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_pitch_render`

Afinar una frase monofónica sin conexión — La curva produce PCM16 mono con la duración original.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_pitch_render(
    const portable_dsp_c_pitch_plan* plan, const int16_t* source, size_t frames,
    int16_t* destination, size_t capacity);
```

[`c_api.h L100`](../portable-dsp/include/portable_dsp/c_api.h#L100) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_inspect`

Reservar espacio para la reverberación — Conoces la longitud de salida, la cola y la latencia en fotogramas.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_inspect(
    const char* text, size_t bytes, portable_dsp_c_reverb_info* result);
```

[`c_api.h L122`](../portable-dsp/include/portable_dsp/c_api.h#L122) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_render`

Añadir ambiente a una grabación — Escribe audio estéreo intercalado a 48 kHz con la reverberación elegida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_render(
    const char* text, size_t bytes, const portable_dsp_c_reverb_input* source,
    const portable_dsp_c_reverb_input* key, float* stereo, size_t capacity);
```

[`c_api.h L128`](../portable-dsp/include/portable_dsp/c_api.h#L128) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_process_gain`

Ajustar todo el clip con un factor fijo — Modifica las muestras en el mismo búfer. Con 0,5 la amplitud se reduce a la mitad.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(
    float* samples, size_t sample_count, float linear_gain);
```

[`c_api.h L136`](../portable-dsp/include/portable_dsp/c_api.h#L136) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_create`

Aplicar un fundido · preparación — Prepara un suavizador de ganancia para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_create(
    size_t max_block_frames, size_t channels, size_t max_events, float initial_gain,
    portable_dsp_c_gain_smoother** result);
```

[`c_api.h L154`](../portable-dsp/include/portable_dsp/c_api.h#L154) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process`

Aplicar un fundido · audio intercalado — Cambia la ganancia gradualmente según los eventos. Modifica el búfer de entrada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process(
    portable_dsp_c_gain_smoother* smoother, float* interleaved, size_t frames, size_t sample_count,
    const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L166`](../portable-dsp/include/portable_dsp/c_api.h#L166) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process_planar`

Aplicar un fundido · canales separados — Cambia la ganancia gradualmente según los eventos. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process_planar(
    portable_dsp_c_gain_smoother* smoother, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L176`](../portable-dsp/include/portable_dsp/c_api.h#L176) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_reset`

Interrumpir un fundido — El siguiente fotograma usa la ganancia indicada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_reset(
    portable_dsp_c_gain_smoother* smoother, float linear_gain);
```

[`c_api.h L182`](../portable-dsp/include/portable_dsp/c_api.h#L182) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_destroy`

Dejar de usar el suavizador de ganancia — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_destroy(
    portable_dsp_c_gain_smoother* smoother);
```

[`c_api.h L184`](../portable-dsp/include/portable_dsp/c_api.h#L184) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_hard_clip`

Dar una distorsión dura a la batería — Recorta la señal amplificada en el límite y la mezcla con la original.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_hard_clip(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L191`](../portable-dsp/include/portable_dsp/c_api.h#L191) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_tanh_saturation`

Suavizar picos con saturación — Una curva tanh redondea los picos antes de mezclar con el original.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_tanh_saturation(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L197`](../portable-dsp/include/portable_dsp/c_api.h#L197) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_delay_create`

Desplazar el audio en el tiempo · preparación — Prepara un retardo para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t delay_frames, portable_dsp_c_delay** result);
```

[`c_api.h L207`](../portable-dsp/include/portable_dsp/c_api.h#L207) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process`

Desplazar el audio en el tiempo · audio intercalado — Retrasa cada canal los fotogramas elegidos. Modifica el búfer de entrada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(
    portable_dsp_c_delay* delay, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L214`](../portable-dsp/include/portable_dsp/c_api.h#L214) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process_planar`

Desplazar el audio en el tiempo · canales separados — Retrasa cada canal los fotogramas elegidos. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process_planar(
    portable_dsp_c_delay* delay, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L224`](../portable-dsp/include/portable_dsp/c_api.h#L224) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_reset`

Reiniciar el retardo tras un salto — Borra el estado anterior y permite reutilizar la instancia.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay);
```

[`c_api.h L229`](../portable-dsp/include/portable_dsp/c_api.h#L229) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_destroy`

Dejar de usar el retardo — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay);
```

[`c_api.h L232`](../portable-dsp/include/portable_dsp/c_api.h#L232) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_low_pass_create`

Suavizar agudos estridentes · preparación — Prepara un filtro de paso bajo para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    double cutoff_hz, portable_dsp_c_low_pass** result);
```

[`c_api.h L240`](../portable-dsp/include/portable_dsp/c_api.h#L240) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process`

Suavizar agudos estridentes · audio intercalado — Atenúa las frecuencias superiores al corte. Modifica el búfer de entrada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process(
    portable_dsp_c_low_pass* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L246`](../portable-dsp/include/portable_dsp/c_api.h#L246) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process_planar`

Suavizar agudos estridentes · canales separados — Atenúa las frecuencias superiores al corte. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process_planar(
    portable_dsp_c_low_pass* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L251`](../portable-dsp/include/portable_dsp/c_api.h#L251) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_set_cutoff`

Cambiar el brillo durante la reproducción — El nuevo corte se aplica desde el siguiente fotograma sin borrar el historial.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_set_cutoff(
    portable_dsp_c_low_pass* filter, double cutoff_hz);
```

[`c_api.h L258`](../portable-dsp/include/portable_dsp/c_api.h#L258) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_reset`

Reiniciar el filtro de paso bajo tras un salto — Borra el estado anterior y permite reutilizar la instancia.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter);
```

[`c_api.h L262`](../portable-dsp/include/portable_dsp/c_api.h#L262) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_destroy`

Dejar de usar el filtro de paso bajo — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter);
```

[`c_api.h L263`](../portable-dsp/include/portable_dsp/c_api.h#L263) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_first_order_high_pass`

Reducir el ruido grave — Obtienes coeficientes para biquad_create sin modificar el audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L278`](../portable-dsp/include/portable_dsp/c_api.h#L278) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_peaking_eq`

Realzar o atenuar una banda alrededor de una frecuencia — Obtienes coeficientes para biquad_create sin modificar el audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db,
    portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L283`](../portable-dsp/include/portable_dsp/c_api.h#L283) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_notch`

Atenuar una resonancia estrecha — Obtienes coeficientes para biquad_create sin modificar el audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_notch(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L289`](../portable-dsp/include/portable_dsp/c_api.h#L289) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_band_pass`

Dejar pasar una banda de frecuencias — Obtienes coeficientes para biquad_create sin modificar el audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L294`](../portable-dsp/include/portable_dsp/c_api.h#L294) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_low_shelf`

Ajustar el conjunto de los graves — Obtienes coeficientes para biquad_create sin modificar el audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L300`](../portable-dsp/include/portable_dsp/c_api.h#L300) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_high_shelf`

Ajustar el conjunto de los agudos — Obtienes coeficientes para biquad_create sin modificar el audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L305`](../portable-dsp/include/portable_dsp/c_api.h#L305) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_create`

Aplicar los coeficientes de ecualización · preparación — Prepara un filtro biquad para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_biquad_coefficients* coefficients, portable_dsp_c_biquad** result);
```

[`c_api.h L312`](../portable-dsp/include/portable_dsp/c_api.h#L312) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process`

Aplicar los coeficientes de ecualización · audio intercalado — Filtra cada canal con los coeficientes copiados. Modifica el búfer de entrada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process(
    portable_dsp_c_biquad* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L319`](../portable-dsp/include/portable_dsp/c_api.h#L319) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process_planar`

Aplicar los coeficientes de ecualización · canales separados — Filtra cada canal con los coeficientes copiados. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process_planar(
    portable_dsp_c_biquad* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L323`](../portable-dsp/include/portable_dsp/c_api.h#L323) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_reset`

Reiniciar el filtro biquad tras un salto — Borra el estado anterior y permite reutilizar la instancia.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_reset(portable_dsp_c_biquad* filter);
```

[`c_api.h L326`](../portable-dsp/include/portable_dsp/c_api.h#L326) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_destroy`

Dejar de usar el filtro biquad — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_biquad_destroy(portable_dsp_c_biquad* filter);
```

[`c_api.h L327`](../portable-dsp/include/portable_dsp/c_api.h#L327) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_create`

Aplicar una respuesta al impulso finita · preparación — Prepara un filtro FIR para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const double* coefficients, size_t tap_count, portable_dsp_c_fir** result);
```

[`c_api.h L335`](../portable-dsp/include/portable_dsp/c_api.h#L335) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process`

Aplicar una respuesta al impulso finita · audio intercalado — Calcula la convolución de cada canal con los coeficientes dados. Modifica el búfer de entrada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process(
    portable_dsp_c_fir* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L342`](../portable-dsp/include/portable_dsp/c_api.h#L342) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process_planar`

Aplicar una respuesta al impulso finita · canales separados — Calcula la convolución de cada canal con los coeficientes dados. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process_planar(
    portable_dsp_c_fir* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L346`](../portable-dsp/include/portable_dsp/c_api.h#L346) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_reset`

Reiniciar el filtro FIR tras un salto — Borra el estado anterior y permite reutilizar la instancia.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter);
```

[`c_api.h L349`](../portable-dsp/include/portable_dsp/c_api.h#L349) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_destroy`

Dejar de usar el filtro FIR — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter);
```

[`c_api.h L350`](../portable-dsp/include/portable_dsp/c_api.h#L350) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_compressor_preflight`

Estimar la memoria del compresor — Indica los bytes de trabajo o el campo no válido sin crear el compresor.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_preflight(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t detector_channels,
    size_t max_events, size_t max_scratch_bytes, const portable_dsp_c_compressor_settings* settings,
    portable_dsp_c_compressor_preflight_result* result);
```

[`c_api.h L398`](../portable-dsp/include/portable_dsp/c_api.h#L398) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create`

Equilibrar una toma vocal · preparación — Prepara un compresor para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L405`](../portable-dsp/include/portable_dsp/c_api.h#L405) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create_with_curve`

Automatizar la compresión dentro del bloque — Reserva espacio para max_events cambios de curva por bloque.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create_with_curve(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_events,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L412`](../portable-dsp/include/portable_dsp/c_api.h#L412) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process`

Equilibrar una toma vocal · audio intercalado — Usa una envolvente común para atenuar los pasajes fuertes. Modifica el búfer de entrada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L419`](../portable-dsp/include/portable_dsp/c_api.h#L419) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_planar`

Equilibrar una toma vocal · canales separados — Usa una envolvente común para atenuar los pasajes fuertes. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L429`](../portable-dsp/include/portable_dsp/c_api.h#L429) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain`

Atenuar el bajo con el bombo — Una señal externa controla la ganancia del audio intercalado.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
```

[`c_api.h L440`](../portable-dsp/include/portable_dsp/c_api.h#L440) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_planar`

Atenuar una mezcla con canales separados — El detector controla una envolvente común a todos los canales.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

[`c_api.h L449`](../portable-dsp/include/portable_dsp/c_api.h#L449) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_curve_planar`

Sincronizar cambios de compresión con el pulso — Cada cambio de curva se aplica antes del fotograma indicado del bloque planar.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_curve_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels,
    const portable_dsp_c_compressor_curve_event* events, size_t event_count);
```

[`c_api.h L461`](../portable-dsp/include/portable_dsp/c_api.h#L461) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_reset`

Iniciar otra toma — Borra la envolvente y conserva la curva de compresión.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_reset(portable_dsp_c_compressor* compressor);
```

[`c_api.h L466`](../portable-dsp/include/portable_dsp/c_api.h#L466) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_destroy`

Dejar de usar el compresor — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_compressor_destroy(portable_dsp_c_compressor* compressor);
```

[`c_api.h L467`](../portable-dsp/include/portable_dsp/c_api.h#L467) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_sample_peak_limiter_create`

Limitar los picos de las muestras · preparación — Prepara un limitador de picos de muestra sin anticipación para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L474`](../portable-dsp/include/portable_dsp/c_api.h#L474) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process`

Limitar los picos de las muestras · audio intercalado — Reduce los picos con ganancia vinculada entre canales. Modifica el búfer de entrada.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L481`](../portable-dsp/include/portable_dsp/c_api.h#L481) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process_planar`

Limitar los picos de las muestras · canales separados — Reduce los picos con ganancia vinculada entre canales. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process_planar(
    portable_dsp_c_sample_peak_limiter* limiter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L488`](../portable-dsp/include/portable_dsp/c_api.h#L488) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_reset`

Reiniciar el limitador de picos de muestra tras un salto — Borra el estado anterior y permite reutilizar la instancia.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L491`](../portable-dsp/include/portable_dsp/c_api.h#L491) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_destroy`

Dejar de usar el limitador de picos de muestra — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L493`](../portable-dsp/include/portable_dsp/c_api.h#L493) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_max_lookahead_frames`

Ajustar la anticipación a la memoria disponible — Obtienes el máximo de fotogramas. Cero indica que no cabe anticipación.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_history_bytes, size_t* result);
```

[`c_api.h L500`](../portable-dsp/include/portable_dsp/c_api.h#L500) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_create_lookahead`

Anticipar picos antes de la salida — Prepara un limitador con el retardo solicitado dentro del presupuesto de memoria.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create_lookahead(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, size_t lookahead_frames, size_t max_history_bytes,
    portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L507`](../portable-dsp/include/portable_dsp/c_api.h#L507) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_latency_frames`

Alinear la pista limitada con las demás — Obtienes el retardo en fotogramas para compensarlo.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_latency_frames(
    const portable_dsp_c_sample_peak_limiter* limiter, size_t* result);
```

[`c_api.h L511`](../portable-dsp/include/portable_dsp/c_api.h#L511) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain`

Completar una exportación con anticipación — Recuperas audio intercalado pendiente y el número de fotogramas escritos.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t capacity_frames,
    size_t sample_count, size_t* written);
```

[`c_api.h L519`](../portable-dsp/include/portable_dsp/c_api.h#L519) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain_planar`

Conservar el final de cada canal — Escribe las muestras pendientes por canal e indica los fotogramas escritos.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain_planar(
    portable_dsp_c_sample_peak_limiter* limiter, float* const* outputs, size_t capacity_frames,
    size_t channel_count, size_t* written);
```

[`c_api.h L528`](../portable-dsp/include/portable_dsp/c_api.h#L528) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sine_voice_create`

Tocar una melodía monofónica · preparación — Prepara un oscilador sinusoidal monofónico para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t attack_frames, size_t release_frames, size_t max_events, portable_dsp_c_sine_voice** result);
```

[`c_api.h L550`](../portable-dsp/include/portable_dsp/c_api.h#L550) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render`

Tocar una melodía monofónica · audio intercalado — Escribe una onda sinusoidal según los eventos de nota. Sobrescribe el búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render(
    portable_dsp_c_sine_voice* voice, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L565`](../portable-dsp/include/portable_dsp/c_api.h#L565) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render_planar`

Tocar una melodía monofónica · canales separados — Escribe una onda sinusoidal según los eventos de nota. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render_planar(
    portable_dsp_c_sine_voice* voice, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L574`](../portable-dsp/include/portable_dsp/c_api.h#L574) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_reset`

Reiniciar el oscilador sinusoidal monofónico tras un salto — Borra el estado anterior y permite reutilizar la instancia.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_reset(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L577`](../portable-dsp/include/portable_dsp/c_api.h#L577) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_destroy`

Dejar de usar el oscilador sinusoidal monofónico — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_destroy(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L578`](../portable-dsp/include/portable_dsp/c_api.h#L578) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_create`

Tocar acordes · preparación — Prepara un banco de voces sinusoidales para varios bloques.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_sine_voice_pool_settings* settings, portable_dsp_c_sine_voice_pool** result);
```

[`c_api.h L593`](../portable-dsp/include/portable_dsp/c_api.h#L593) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render`

Tocar acordes · audio intercalado — Mezcla voces simultáneas hasta el límite preparado. Sobrescribe el búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render(
    portable_dsp_c_sine_voice_pool* pool, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L601`](../portable-dsp/include/portable_dsp/c_api.h#L601) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render_planar`

Tocar acordes · canales separados — Mezcla voces simultáneas hasta el límite preparado. Cada canal tiene su propio búfer de salida.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render_planar(
    portable_dsp_c_sine_voice_pool* pool, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L606`](../portable-dsp/include/portable_dsp/c_api.h#L606) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_reset`

Reiniciar el banco de voces sinusoidales tras un salto — Borra el estado anterior y permite reutilizar la instancia.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_reset(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L609`](../portable-dsp/include/portable_dsp/c_api.h#L609) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_destroy`

Dejar de usar el banco de voces sinusoidales — Libera los recursos e invalida la instancia.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_destroy(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L610`](../portable-dsp/include/portable_dsp/c_api.h#L610) · [↑ Portable DSP](#dsp-sine_voice_create)

### `ostf_hpss_v1`

Separar una grabación corta en memoria — Obtienes componentes armónicos y percusivos con la longitud original.

```c
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

[`ostf_hpss.h L13`](../source-separation/include/ostf_hpss.h#L13) · [↑ HPSS](#hpss)

### `ostf_separation_method_v1`

Enumerar métodos de separación — Obtienes un nombre por índice hasta NULL.

```c
const char *ostf_separation_method_v1(size_t index);
```

[`ostf_hpss.h L18`](../source-separation/include/ostf_hpss.h#L18) · [↑ HPSS](#hpss)

### `ostf_separation_role_v1`

Etiquetar las pistas de salida — Obtienes el nombre de la función de cada salida o NULL si no existe.

```c
const char *ostf_separation_role_v1(const char *method, size_t output);
```

[`ostf_hpss.h L19`](../source-separation/include/ostf_hpss.h#L19) · [↑ HPSS](#hpss)

### `ostf_hpss_blocks_v1`

Separar una grabación larga por bloques — La función de escritura recibe ambos componentes y se cuentan los fotogramas aceptados.

```c
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
                        size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
                        ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
                        uint64_t *written_frames);
```

[`ostf_hpss.h L31`](../source-separation/include/ostf_hpss.h#L31) · [↑ HPSS](#hpss)

### `ostf_separation_query_v1`

Elegir un método según la salida deseada — Consultas la versión, los datos del modelo y las funciones de las salidas.

```c
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
```

[`ostf_separation.h L36`](../source-separation/include/ostf_separation.h#L36) · [↑ Separation](#separation)

### `ostf_separation_run_v1`

Separar un fragmento sin conexión — Recibes salidas sincronizadas por función. Consérvalas solo si el estado es cero.

```c
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L57`](../source-separation/include/ostf_separation.h#L57) · [↑ Separation](#separation)

### `ostf_separation_run_pitch_v1`

Seguir una melodía con frecuencias conocidas — Obtienes la señal guiada por tono y el residuo alineados con la entrada.

```c
int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L76`](../source-separation/include/ostf_separation.h#L76) · [↑ Separation](#separation)
