<a id="songs-and-example-files--デモ曲とサンプルファイル"></a>
# Canciones de demostración y archivos de ejemplo

[![English](../../../images/nav/lang-en.svg)](../../en/examples/README.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/examples/README.md) [![Español](../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/examples/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../examples/README.md)


[Revisar el PDF antes de preparar Core](sdk/score-recognition/README.md)


[Leer la consonante que precede a una nota](../../../guides/es/score.md#phoneme-window) · [Leer la letra de un pasaje vocal](../../../guides/es/score.md#lyric-window)

[Sincronizar por separado las vistas vocales y de efectos](../../../../examples/sdk/daw-extensions/README.md)

[Compartir una sesión y guardar de forma condicional en un DAW sin OSTF](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

[Repita el ritmo en la repetición](../../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [El juego y el modo de ejecutar](../../../guides/es/score.md#visit-parts)

**Frases repetidas** — Por ejemplo, volver a la misma posición de puntuación con otra toma. [Un solo core](../../../../examples/sdk/visit-note-window/repeat.ostf) · [Descripción](../../../guides/es/score.md#visit-note-window) · [Python](../../../../examples/sdk/visit-note-window/read.py) · [JavaScript](../../../../examples/sdk/visit-note-window/read.mjs)

Abre OSTF Core (.ostf) para leer las notas y los acordes, u OSTFP (.ostfp) para abrir el proyecto y sus archivos. En GitHub, selecciona «Download raw file» para guardar una copia. Escucha los WAV en tu reproductor habitual. [OSTF 6.0.0 estándar](../spec/6.0/SPECIFICATION.md)

[PCM 16/24](../../../guides/es/audio.md#pcm-depth) · [JavaScript](../../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../../examples/sdk/pcm-depth/compare.py)

<a id="send-two-channels-to-one-bus"></a>
## Enviar dos canales al mismo bus

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../../../../examples/sdk/mixer-sends/read.mjs) · [Python](../../../../examples/sdk/mixer-sends/read.py)

<a id="ostf-600--ostfp-manifest-200"></a>
## OSTF 6.0.0 · OSTFP Manifiesto 2.0.0

| Canción / Canción | Score | Proyecto | Lo que hay que probar / ver |
|---|---|---|---|
| **A path into the chorus** | [OSTF](../../../../examples/6.0/a-path-into-the-chorus.ostf) | [OSTFP](../../../../examples/6.0/a-path-into-the-chorus.ostfp) | Verse y Horus de cada 8 bar chord progresión, melodía y lyrics en japonés. El puntuación individual y el puntuación en el paquete son las mismas líneas de bajos. Comparar la forma con el [5.4 El resultado](../../../../examples/5.4/02-expanded-song.ostf). |
| **Daybreak** | [El juego original de A · OSTF](../../../../examples/sdk/workshop/song/base.ostf) | [El juego que cambió la base B · OSTFP](../../../../examples/sdk/workshop/song/variation.ostfp) | 6/8 Time Signature, 6 bar. En el 4o bar, la base cambia. Comparación [A · WAV](../../../../examples/sdk/workshop/song/base.wav) y [B · WAV](../../../../examples/sdk/workshop/song/variation.wav) de 7,5 segundos. |

El Daybreak[Especificaciones (Lite 1.0.0)](../../../../examples/sdk/workshop/daybreak.ostfl)También se abre. Aquí están los procedimientos y gráficos para reproducir el sonido. [Ver el tutorial](../../../guides/es/workshop.md#song)

<a id="ostf-540--original-examples--旧版の実例"></a>
## OSTF 5.4.0 · Exemplos originales / Exemplos de la versión anterior

Los 13 archivos a continuación conservan los bytes y nombres de archivo de la [Distribución 5.4.0](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip). Sus proyectos utilizan el Manifiesto 1.4.0. Los catálogos contienen escenarios escritos. [Guía de ejemplo original](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/EXAMPLES_GUIDE.md) · [Política de licencia original](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/LICENSE-POLICY.md) · [Avisos](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/NOTICE.md)

|Objeto| Archivos |
|---|---|
|Canción| [01 · poco](../../../../examples/5.4/01-song.ostfl.json) · [0 0 0 0 0 0 0 0](../../../../examples/5.4/02-expanded-song.ostf) |
|expresión musical| [03 · Proyecto de expresión](../../../../examples/5.4/03-musical-expression.ostfp) |
|Procesamiento portátil| [04 · DSP portátil](../../../../examples/5.4/04-portable-dsp.ostfp) · [05 · Retenido-audio alternativa](../../../../examples/5.4/05-dsp-fallback.ostfp) |
|Conversión y intercambio| [06 · Menos reportes de pérdidas](../../../../examples/5.4/06-lite-loss-report.json) · [07 · Implementación del perfil](../../../../examples/5.4/07-implementation-profile.json) · [08 · Intercambio efectivo](../../../../examples/5.4/08-efficient-exchange.json) |
|Reproducibility| [09 · Proyecto de reproductividad](../../../../examples/5.4/09-reproducibility.ostfp) |
|Generación| [· Proyecto portátil](../../../../examples/5.4/10-generative-portable-project.ostfp) · [11 · Subvención](../../../../examples/5.4/11-generation-submit.json) · [12 · Proyecto candidato](../../../../examples/5.4/12-generation-candidate.ostfp) · [· Intercambio de generaciones](../../../../examples/5.4/13-generation-exchange.json) |

[Resumir un teclado después de una brecha de salida / Resumir la fuente de sonido del teclado después de detener el suministro](sdk/keys-recovery/README.md)
