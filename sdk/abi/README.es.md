# Referencia de la ABI de C del SDK de OSTF

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[Referencia de API](../reference/README.es.md)

Elige una tarea para consultar las firmas en C. Cada nombre enlaza con su declaración. Consulta los tipos, las convenciones de llamada y los códigos de estado en la cabecera correspondiente. Esta lista refleja la rama de desarrollo. Comprueba los símbolos de la versión instalada. Texto con asistencia automática.

- [Comprobar un proyecto OSTFP antes de abrirlo](#ostfp) · OSTFP (6)
- [Procesar o sintetizar audio](#portable-dsp) · Portable DSP (70)
- [Separar componentes armónicos y percusivos](#hpss) · HPSS (4)
- [Buscar métodos o aislar un tono guiado](#separation) · Separation (3)

## OSTFP

[`package_c.h`](../cpp/include/ostf/package_c.h) · [Ejemplo en C](../../examples/sdk/check_ostfp_package_c.c)

Comprueba que `ostf_package_c_abi_version()` devuelva 1 independientemente de DSP. En la comprobación previa, pasa NULL y capacidad cero para obtener el tamaño del JSON en bytes sin terminador. Reserva memoria y repite la llamada con las mismas entradas. Incluso con OK, revisa si hay problemas que impidan abrir el proyecto.

### [`ostf_package_c_abi_version`](../cpp/include/ostf/package_c.h#L58)

```c
OSTF_PACKAGE_C_API uint32_t OSTF_PACKAGE_C_CALL ostf_package_c_abi_version(void);
```

### [`ostf_package_status_code_v1`](../cpp/include/ostf/package_c.h#L61)

```c
OSTF_PACKAGE_C_API const char* OSTF_PACKAGE_C_CALL ostf_package_status_code_v1(int32_t status);
```

### [`ostf_package_check_archive_sha256_v1`](../cpp/include/ostf/package_c.h#L69)

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_check_archive_sha256_v1(
    const uint8_t* archive, uint64_t archive_size, uint64_t max_archive_bytes,
    const char* expected_sha256, uint64_t expected_size);
```

### [`ostf_package_preflight_external_assets_v1`](../cpp/include/ostf/package_c.h#L85)

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_external_assets_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

### [`ostf_package_preflight_opening_v1`](../cpp/include/ostf/package_c.h#L104)

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

### [`ostf_package_preflight_reviewed_opening_v1`](../cpp/include/ostf/package_c.h#L115)

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_reviewed_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, const char* expected_sha256, uint64_t expected_size,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size);
```


## Portable DSP

[`c_api.h`](../portable-dsp/include/portable_dsp/c_api.h) · [Ejemplo en C](../portable-dsp/examples/c-api/main.c)

Comprueba que `portable_dsp_c_abi_version()` devuelva 1. Enumera los identificadores desde cero hasta NULL para detectar opciones como `offline-pitch-v1`. Serializa las llamadas a cada instancia y destrúyela tras el último bloque. Para aplicar ganancia a 512 fotogramas estéreo, indica 1024 muestras.

### [`portable_dsp_c_abi_version`](../portable-dsp/include/portable_dsp/c_api.h#L41)

```c
PORTABLE_DSP_C_API uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void);
```

### [`portable_dsp_c_capability_id`](../portable-dsp/include/portable_dsp/c_api.h#L64)

```c
PORTABLE_DSP_C_API const char* PORTABLE_DSP_C_CALL portable_dsp_c_capability_id(size_t index);
```

### [`portable_dsp_c_pitch_render`](../portable-dsp/include/portable_dsp/c_api.h#L100)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_pitch_render(
    const portable_dsp_c_pitch_plan* plan, const int16_t* source, size_t frames,
    int16_t* destination, size_t capacity);
```

### [`portable_dsp_c_reverb_inspect`](../portable-dsp/include/portable_dsp/c_api.h#L122)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_inspect(
    const char* text, size_t bytes, portable_dsp_c_reverb_info* result);
```

### [`portable_dsp_c_reverb_render`](../portable-dsp/include/portable_dsp/c_api.h#L128)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_render(
    const char* text, size_t bytes, const portable_dsp_c_reverb_input* source,
    const portable_dsp_c_reverb_input* key, float* stereo, size_t capacity);
```

### [`portable_dsp_c_process_gain`](../portable-dsp/include/portable_dsp/c_api.h#L136)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(
    float* samples, size_t sample_count, float linear_gain);
```

### [`portable_dsp_c_gain_smoother_create`](../portable-dsp/include/portable_dsp/c_api.h#L154)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_create(
    size_t max_block_frames, size_t channels, size_t max_events, float initial_gain,
    portable_dsp_c_gain_smoother** result);
```

### [`portable_dsp_c_gain_smoother_process`](../portable-dsp/include/portable_dsp/c_api.h#L166)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process(
    portable_dsp_c_gain_smoother* smoother, float* interleaved, size_t frames, size_t sample_count,
    const portable_dsp_c_gain_event* events, size_t event_count);
```

### [`portable_dsp_c_gain_smoother_process_planar`](../portable-dsp/include/portable_dsp/c_api.h#L176)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process_planar(
    portable_dsp_c_gain_smoother* smoother, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const portable_dsp_c_gain_event* events, size_t event_count);
```

### [`portable_dsp_c_gain_smoother_reset`](../portable-dsp/include/portable_dsp/c_api.h#L182)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_reset(
    portable_dsp_c_gain_smoother* smoother, float linear_gain);
```

### [`portable_dsp_c_gain_smoother_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L184)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_destroy(
    portable_dsp_c_gain_smoother* smoother);
```

### [`portable_dsp_c_process_hard_clip`](../portable-dsp/include/portable_dsp/c_api.h#L191)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_hard_clip(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

### [`portable_dsp_c_process_tanh_saturation`](../portable-dsp/include/portable_dsp/c_api.h#L197)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_tanh_saturation(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

### [`portable_dsp_c_delay_create`](../portable-dsp/include/portable_dsp/c_api.h#L207)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t delay_frames, portable_dsp_c_delay** result);
```

### [`portable_dsp_c_delay_process`](../portable-dsp/include/portable_dsp/c_api.h#L214)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(
    portable_dsp_c_delay* delay, float* interleaved, size_t frames, size_t sample_count);
```

### [`portable_dsp_c_delay_process_planar`](../portable-dsp/include/portable_dsp/c_api.h#L224)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process_planar(
    portable_dsp_c_delay* delay, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

### [`portable_dsp_c_delay_reset`](../portable-dsp/include/portable_dsp/c_api.h#L229)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay);
```

### [`portable_dsp_c_delay_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L232)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay);
```

### [`portable_dsp_c_low_pass_create`](../portable-dsp/include/portable_dsp/c_api.h#L240)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    double cutoff_hz, portable_dsp_c_low_pass** result);
```

### [`portable_dsp_c_low_pass_process`](../portable-dsp/include/portable_dsp/c_api.h#L246)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process(
    portable_dsp_c_low_pass* filter, float* interleaved, size_t frames, size_t sample_count);
```

### [`portable_dsp_c_low_pass_process_planar`](../portable-dsp/include/portable_dsp/c_api.h#L251)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process_planar(
    portable_dsp_c_low_pass* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

### [`portable_dsp_c_low_pass_set_cutoff`](../portable-dsp/include/portable_dsp/c_api.h#L258)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_set_cutoff(
    portable_dsp_c_low_pass* filter, double cutoff_hz);
```

### [`portable_dsp_c_low_pass_reset`](../portable-dsp/include/portable_dsp/c_api.h#L262)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter);
```

### [`portable_dsp_c_low_pass_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L263)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter);
```

### [`portable_dsp_c_design_first_order_high_pass`](../portable-dsp/include/portable_dsp/c_api.h#L278)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz, portable_dsp_c_biquad_coefficients* result);
```

### [`portable_dsp_c_design_peaking_eq`](../portable-dsp/include/portable_dsp/c_api.h#L283)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db,
    portable_dsp_c_biquad_coefficients* result);
```

### [`portable_dsp_c_design_notch`](../portable-dsp/include/portable_dsp/c_api.h#L289)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_notch(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

### [`portable_dsp_c_design_band_pass`](../portable-dsp/include/portable_dsp/c_api.h#L294)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

### [`portable_dsp_c_design_low_shelf`](../portable-dsp/include/portable_dsp/c_api.h#L300)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

### [`portable_dsp_c_design_high_shelf`](../portable-dsp/include/portable_dsp/c_api.h#L305)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

### [`portable_dsp_c_biquad_create`](../portable-dsp/include/portable_dsp/c_api.h#L312)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_biquad_coefficients* coefficients, portable_dsp_c_biquad** result);
```

### [`portable_dsp_c_biquad_process`](../portable-dsp/include/portable_dsp/c_api.h#L319)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process(
    portable_dsp_c_biquad* filter, float* interleaved, size_t frames, size_t sample_count);
```

### [`portable_dsp_c_biquad_process_planar`](../portable-dsp/include/portable_dsp/c_api.h#L323)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process_planar(
    portable_dsp_c_biquad* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

### [`portable_dsp_c_biquad_reset`](../portable-dsp/include/portable_dsp/c_api.h#L326)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_reset(portable_dsp_c_biquad* filter);
```

### [`portable_dsp_c_biquad_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L327)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_biquad_destroy(portable_dsp_c_biquad* filter);
```

### [`portable_dsp_c_fir_create`](../portable-dsp/include/portable_dsp/c_api.h#L335)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const double* coefficients, size_t tap_count, portable_dsp_c_fir** result);
```

### [`portable_dsp_c_fir_process`](../portable-dsp/include/portable_dsp/c_api.h#L342)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process(
    portable_dsp_c_fir* filter, float* interleaved, size_t frames, size_t sample_count);
```

### [`portable_dsp_c_fir_process_planar`](../portable-dsp/include/portable_dsp/c_api.h#L346)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process_planar(
    portable_dsp_c_fir* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

### [`portable_dsp_c_fir_reset`](../portable-dsp/include/portable_dsp/c_api.h#L349)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter);
```

### [`portable_dsp_c_fir_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L350)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter);
```

### [`portable_dsp_c_compressor_preflight`](../portable-dsp/include/portable_dsp/c_api.h#L398)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_preflight(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t detector_channels,
    size_t max_events, size_t max_scratch_bytes, const portable_dsp_c_compressor_settings* settings,
    portable_dsp_c_compressor_preflight_result* result);
```

### [`portable_dsp_c_compressor_create`](../portable-dsp/include/portable_dsp/c_api.h#L405)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

### [`portable_dsp_c_compressor_create_with_curve`](../portable-dsp/include/portable_dsp/c_api.h#L412)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create_with_curve(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_events,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

### [`portable_dsp_c_compressor_process`](../portable-dsp/include/portable_dsp/c_api.h#L419)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count);
```

### [`portable_dsp_c_compressor_process_planar`](../portable-dsp/include/portable_dsp/c_api.h#L429)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

### [`portable_dsp_c_compressor_process_sidechain`](../portable-dsp/include/portable_dsp/c_api.h#L440)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
```

### [`portable_dsp_c_compressor_process_sidechain_planar`](../portable-dsp/include/portable_dsp/c_api.h#L449)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

### [`portable_dsp_c_compressor_process_sidechain_curve_planar`](../portable-dsp/include/portable_dsp/c_api.h#L461)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_curve_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels,
    const portable_dsp_c_compressor_curve_event* events, size_t event_count);
```

### [`portable_dsp_c_compressor_reset`](../portable-dsp/include/portable_dsp/c_api.h#L466)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_reset(portable_dsp_c_compressor* compressor);
```

### [`portable_dsp_c_compressor_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L467)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_compressor_destroy(portable_dsp_c_compressor* compressor);
```

### [`portable_dsp_c_sample_peak_limiter_create`](../portable-dsp/include/portable_dsp/c_api.h#L474)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, portable_dsp_c_sample_peak_limiter** result);
```

### [`portable_dsp_c_sample_peak_limiter_process`](../portable-dsp/include/portable_dsp/c_api.h#L481)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t frames, size_t sample_count);
```

### [`portable_dsp_c_sample_peak_limiter_process_planar`](../portable-dsp/include/portable_dsp/c_api.h#L488)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process_planar(
    portable_dsp_c_sample_peak_limiter* limiter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

### [`portable_dsp_c_sample_peak_limiter_reset`](../portable-dsp/include/portable_dsp/c_api.h#L491)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(
    portable_dsp_c_sample_peak_limiter* limiter);
```

### [`portable_dsp_c_sample_peak_limiter_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L493)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(
    portable_dsp_c_sample_peak_limiter* limiter);
```

### [`portable_dsp_c_sample_peak_limiter_max_lookahead_frames`](../portable-dsp/include/portable_dsp/c_api.h#L500)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_history_bytes, size_t* result);
```

### [`portable_dsp_c_sample_peak_limiter_create_lookahead`](../portable-dsp/include/portable_dsp/c_api.h#L507)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create_lookahead(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, size_t lookahead_frames, size_t max_history_bytes,
    portable_dsp_c_sample_peak_limiter** result);
```

### [`portable_dsp_c_sample_peak_limiter_latency_frames`](../portable-dsp/include/portable_dsp/c_api.h#L511)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_latency_frames(
    const portable_dsp_c_sample_peak_limiter* limiter, size_t* result);
```

### [`portable_dsp_c_sample_peak_limiter_drain`](../portable-dsp/include/portable_dsp/c_api.h#L519)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t capacity_frames,
    size_t sample_count, size_t* written);
```

### [`portable_dsp_c_sample_peak_limiter_drain_planar`](../portable-dsp/include/portable_dsp/c_api.h#L528)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain_planar(
    portable_dsp_c_sample_peak_limiter* limiter, float* const* outputs, size_t capacity_frames,
    size_t channel_count, size_t* written);
```

### [`portable_dsp_c_sine_voice_create`](../portable-dsp/include/portable_dsp/c_api.h#L550)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t attack_frames, size_t release_frames, size_t max_events, portable_dsp_c_sine_voice** result);
```

### [`portable_dsp_c_sine_voice_render`](../portable-dsp/include/portable_dsp/c_api.h#L565)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render(
    portable_dsp_c_sine_voice* voice, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

### [`portable_dsp_c_sine_voice_render_planar`](../portable-dsp/include/portable_dsp/c_api.h#L574)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render_planar(
    portable_dsp_c_sine_voice* voice, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

### [`portable_dsp_c_sine_voice_reset`](../portable-dsp/include/portable_dsp/c_api.h#L577)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_reset(portable_dsp_c_sine_voice* voice);
```

### [`portable_dsp_c_sine_voice_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L578)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_destroy(portable_dsp_c_sine_voice* voice);
```

### [`portable_dsp_c_sine_voice_pool_create`](../portable-dsp/include/portable_dsp/c_api.h#L593)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_sine_voice_pool_settings* settings, portable_dsp_c_sine_voice_pool** result);
```

### [`portable_dsp_c_sine_voice_pool_render`](../portable-dsp/include/portable_dsp/c_api.h#L601)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render(
    portable_dsp_c_sine_voice_pool* pool, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

### [`portable_dsp_c_sine_voice_pool_render_planar`](../portable-dsp/include/portable_dsp/c_api.h#L606)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render_planar(
    portable_dsp_c_sine_voice_pool* pool, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

### [`portable_dsp_c_sine_voice_pool_reset`](../portable-dsp/include/portable_dsp/c_api.h#L609)

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_reset(portable_dsp_c_sine_voice_pool* pool);
```

### [`portable_dsp_c_sine_voice_pool_destroy`](../portable-dsp/include/portable_dsp/c_api.h#L610)

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_destroy(portable_dsp_c_sine_voice_pool* pool);
```


## HPSS

[`ostf_hpss.h`](../source-separation/include/ostf_hpss.h) · [Ejemplo en C](../source-separation/examples/installed-c/main.c)

Solo para procesamiento fuera de línea. Usa tres búferes intercalados sin solapamiento, cada uno de fotogramas × canales valores float. La entrada debe ser finita y estar en [−1, 1]. Si falla el procesamiento por bloques, descarta la salida parcial aunque written_frames sea positivo.

### [`ostf_hpss_v1`](../source-separation/include/ostf_hpss.h#L13)

```c
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

### [`ostf_separation_method_v1`](../source-separation/include/ostf_hpss.h#L18)

```c
const char *ostf_separation_method_v1(size_t index);
```

### [`ostf_separation_role_v1`](../source-separation/include/ostf_hpss.h#L19)

```c
const char *ostf_separation_role_v1(const char *method, size_t output);
```

### [`ostf_hpss_blocks_v1`](../source-separation/include/ostf_hpss.h#L31)

```c
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
                        size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
                        ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
                        uint64_t *written_frames);
```


## Separation

[`ostf_separation.h`](../source-separation/include/ostf_separation.h) · [Ejemplo en C](../source-separation/examples/installed-c/pitch.c)

Consulta cada capacidad desde cero hasta NULL. Los metadatos pertenecen a la biblioteca. Los componentes armónicos y percusivos no identifican instrumentos individuales. Mantén la guía de tono intacta durante la llamada. Fuera de los intervalos, la señal objetivo queda en silencio y el residuo conserva la entrada.

### [`ostf_separation_query_v1`](../source-separation/include/ostf_separation.h#L36)

```c
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
```

### [`ostf_separation_run_v1`](../source-separation/include/ostf_separation.h#L57)

```c
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

### [`ostf_separation_run_pitch_v1`](../source-separation/include/ostf_separation.h#L76)

```c
int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```
