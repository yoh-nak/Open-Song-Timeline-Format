<a id="sdk-0100-release-candidate"></a>
# Versión candidata del SDK 0.10.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.10.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.10.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.10.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.10.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.10.0.md)



Aplica saturación suave para redondear los transitorios de audio mono o estéreo ya decodificado. El host puede consultar la capacidad serial-dsp-tanh y procesar su grafo Portable DSP. Con drive, ceiling y mix en uno, las amplitudes +1 y −1 producen aproximadamente +0,761594 y −0,761594.

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-tanh`

El procesador existente acepta ajustes fijos para ambas ediciones compatibles de Portable DSP. La tolerancia de tanh es absoluta. Para reproducir los bytes, conserva las muestras renderizadas o identifica y comprueba el entorno real. La automatización y el rendimiento del dispositivo en tiempo real quedan fuera de esta capacidad. Las versiones preliminares de C++ y Rust permiten verificar una grabación referenciada por un archivo de canción independiente y seleccionada por el host.

[PCM](../../../../guides/es/audio.md#soft-saturation) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-tanh.mjs) · [Python](../../../../../examples/sdk/render-tanh.py) · [C++](../../../../../examples/sdk/check_recording.cpp) · [Rust](../../../../../sdk/rust/examples/check_recording.rs)
