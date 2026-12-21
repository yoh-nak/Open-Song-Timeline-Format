<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · En el ejemplo Python --refine-harmonics, las correcciones erróneas bajaron de 16 a cero en 64 mezclas sintéticas de 80 a 200 ms. Se corrigieron los desvíos de ±25 cents en los 16 controles de decaimiento aislado.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · El ejemplo Python --refine-harmonics redujo los ajustes falsos de 16 a 0 en 32 mezclas sintéticas. En cuatro tomas de otro cantante, el error bajó en 7 de 8 casos desafinados frente a la guía sin corregir.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · El ejemplo Python añade --refine-harmonics. Bajó el error del objetivo en los 24 casos desafinados con cuatro vocales de VocalSet. La filtración del acompañamiento aumentó hasta 2,49 dB.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · El ejemplo Python steady-phase/3 acepta tonos estables con decaimiento exponencial. La corrección de +25 cents en un tono sintético de 220 Hz pasó de 6 a 12 de 12 casos. No hubo correcciones erróneas en 96 pruebas con tonos cercanos.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · El ejemplo Python usa steady-phase/2 para reducir correcciones erróneas. Al mezclar 220 Hz con 218 o 222 Hz, los cambios de una guía correcta bajaron de 30 a 0 en 48 casos.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Corrección opcional en el ejemplo Python. Con tonos de 220 y 277 Hz bajó el error a ±25 y ±50 cents. El golpe residual mantuvo el 95,83 % del pico en el fotograma 72000. Las cuatro vocales de VocalSet a +25 cents no cambiaron. Sin seguimiento continuo ni identificación instrumental.

[Extracción guiada por tono](../sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 versión preliminar](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3). Tres particiones coincidieron en clientes C estático y dinámico en Windows x64. Cuatro muestras de VocalSet. Pasan unísonos y armónicos. Sin validación por instrumento, otro sistema ni DAW.

[Resultados de separación](../sdk/source-separation/README.md#separation-result) · HPSS y pistas por instrumento tienen capacidades distintas. En Windows x64 se verificaron clientes C dinámico y estático, 44 bloques, fallos parciales y entrega o descarte de WAV y JSON en Python. No hay métodos por instrumento disponibles ni evaluados.


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

| Registros (1 = más antiguo) | Fechas | Primer título de la página |
|---|---|---|
| [3701–3724](PROGRESS-038.md) | 2026-12-20 | 2026-12-20 OSTFPの操作別判定と復元を公開SDKで照合 |
| [3601–3700](PROGRESS-037.md) | 2026-12-19 – 2026-12-20 | 2026-12-20 · mano から「あの」への声帯音源と音量 |
| [3501–3600](PROGRESS-036.md) | 2026-12-17 – 2026-12-19 | 「かさ」と「かざ」の短い子音 |
| [3401–3500](PROGRESS-035.md) | — | Comprobar el OSTFP revisado antes de abrir los archivos de entrega |
| [3301–3400](PROGRESS-034.md) | — | Reverificar el mismo Tuning derivado de OSTF en dos DAW |
| [3201–3300](PROGRESS-033.md) | — | Verificar los cambios de ganancia y el orden del filtro y el retardo |
| [3101–3200](PROGRESS-032.md) | — | Distinguir tramos no observados y diferencias PCM con las marcas de tiempo |
| [3001–3100](PROGRESS-031.md) | — | Medir la llamada de audio de la cadena lateral CLAP a tres frecuencias |
| [2901–3000](PROGRESS-030.md) | — | Comprueba el WAV y los ajustes de la vista previa al exportar |
| [2801–2900](PROGRESS-029.md) | — | Verificar la conservación de datos AAX guardados fuera del alcance de operaciones nativas |
| [2701–2800](PROGRESS-028.md) | — | Reabrir el OSTFP solo con VST3 tras retirar CLAP |
| [2601–2700](PROGRESS-027.md) | — | Guardar Core y su referencia en la misma revisión del host |
| [2501–2600](PROGRESS-026.md) | — | Reproducir en Linux proyectos de cadena lateral de otros sistemas |
| [2401–2500](PROGRESS-025.md) | — | Conservar una pista mono conectada a un bus estéreo al editar una Visit |
| [2301–2400](PROGRESS-024.md) | — | Guardar la ganancia de la conexión de cadena lateral desde el SDK |
| [2201–2300](PROGRESS-023.md) | — | Renderizar instrumentos C de Portable DSP directamente en búferes por canal |
| [2101–2200](PROGRESS-022.md) | — | Incluir las 100 entradas del archivo 014 en los cuatro índices |
| [2001–2100](PROGRESS-021.md) | — | Generar cuatro compases con los ID de clip del proyecto |
| [1901–2000](PROGRESS-020.md) | — | Revalidar las capturas de Windows y macOS |
| [1801–1900](PROGRESS-019.md) | — | Eliminar el desplazamiento DC de un WAV de 24 bits |
| [1701–1800](PROGRESS-018.md) | — | Colocar bombo y caja en posiciones de corchea en 6/8 |
| [1601–1700](PROGRESS-017.md) | — | Usar una voz sinusoidal monofónica en una aplicación C++ independiente |
| [1501–1600](PROGRESS-016.md) | — | Comparar recortes por ganancia y extremos del WAV de salida |
| [1401–1500](PROGRESS-015.md) | — | Verificar la aceptación de un cambio de tempo en una región grabada |
| [1301–1400](PROGRESS-014.md) | — | Actualizar el título mientras se retrasa el lector de armonía |
| [1201–1300](PROGRESS-013.md) | 2026-11-30 | Comparar una toma con el audio de referencia del proyecto |
| [1101–1200](PROGRESS-012.md) | — | MIDI toma informado antes de la transición. |
| [1001–1100](PROGRESS-011.md) | — | Distinguir la revisión de Render de almacenamiento y la extensión desconocida |
| [901–1000](PROGRESS-010.md) | — | Con C++ Direction se puede obtener la configuración y el candidato de VocalFreedom. |
| [801–900](PROGRESS-009.md) | 2026-11-29 | Validator 5.4.0 estándar para ver la referencia de la canción. |
| [701–800](PROGRESS-008.md) | 2026-11-29 | 2026-11-29 — Rust SDK Expresión, Generación y Reproducibilidad |
| [601–700](PROGRESS-007.md) | 2026-11-28 – 2026-11-29 | 2026-11-29 — Verificar el almacenamiento de velocidad limitada de OSTFP con Production |
| [501–600](PROGRESS-006.md) | 2026-11-28 | 2026-11-28 — Certificación de la historia del candidato Render CLI |
| [401–500](PROGRESS-005.md) | 2026-11-28 | 2026-11-28 — Su voz Take de la sección conecta, derivado, origen y evaluación. |
| [301–400](PROGRESS-004.md) | 2026-11-27 – 2026-11-28 | 2026-11-28 — Comprobar la integridad y referencia de los activos de la OSTFP |
| [201–300](PROGRESS-003.md) | 2026-11-27 | 2026-11-27 — Conversiones de Interchange. |
| [101–200](PROGRESS-002.md) | 2026-11-27 | 2026-11-27 — M5 Divulgado Sesión Comienza y detiene |
| [1–100](PROGRESS-001.md) | 2026-11-26 – 2026-11-27 | 2026-11-27 — El control de los números de la conversión de M3 Lite y la unificación de la salida de UTF-8 |
