<a id="sdk-0110-release-candidate"></a>
# Versión candidata del SDK 0.11.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.11.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.11.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.11.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.11.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.11.0.md)



Compara dos grabaciones para saber si una exportación conserva el audio de referencia. Los SDK de JavaScript y Python comparan WAVE PCM de 16 bits con signo y de 24 bits empaquetados, incluso con la referencia en el proyecto y una toma entregada por el anfitrión. Consulta la capacidad wave-pcm-comparison antes de empezar.

El error de pico indica la mayor diferencia. El RMS también incluye diferencias pequeñas después de un pasaje fuerte. Ambos decodificadores usan una escala entera común de 24 bits con signo. Para el RMS, el SDK suma exactamente los cuadrados, convierte la suma a binary64, divide por el número de muestras, extrae la raíz y divide por 8 388 608. Cambiar el orden de los pares conserva el resultado.

Las entradas deben coincidir en frecuencia de muestreo, canales y cuadros seleccionados. Si una es estéreo y la otra mono, los dos SDK pueden intercambiar una auditoría que identifica la evidencia y explica por qué no hubo comparación numérica. La especificación OSTF sigue en 6.0.0. C++ y Rust siguen en vista previa.

[PCM](../../../../guides/es/audio.md#pcm-depth) · [JavaScript](../../../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../../../examples/sdk/pcm-depth/compare-project.py) · [OSTFP](../../../../../examples/sdk/pcm-depth/reference-project.ostfp) · [API](../../sdk/API_REFERENCE.md)
