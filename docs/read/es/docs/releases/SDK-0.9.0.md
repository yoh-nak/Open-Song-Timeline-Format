<a id="sdk-090-release-candidate"></a>
# Versión candidata del SDK 0.9.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.9.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.9.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.9.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.9.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.9.0.md)



Para controlar los picos de audio mono o estéreo decodificado, pasa al renderizador DSP en serie la frecuencia del grafo y muestras float64le entrelazadas. El grafo especifica la ganancia de entrada, el techo y la mezcla. La llamada devuelve las muestras procesadas o los fotogramas completos anteriores a un fallo numérico.

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-hard-clip`

Las llamadas y los archivos musicales existentes conservan sus firmas y versiones de formato. La capacidad adicional corresponde al recorte duro estático de Portable DSP 1.0 y 1.1. El anfitrión puede seleccionarla independientemente de la oferta de ganancia y retardo. La automatización, la saturación tanh y las garantías de tiempo real quedan fuera de esta oferta. C++ y Rust siguen en vista previa.

[PCM](../../../../guides/es/audio.md#hard-clip) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../../../examples/sdk/render-hard-clip.py)
