# OSTF SDK 0.6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.6.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.6.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.6.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.6.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.6.0.md)


Un editor de canto puede mostrar qué notas comparten una sílaba en el estribillo. En el ejemplo, «Ah» abarca re4 y fa4. El mi4 siguiente no tiene letra.

El SDK 0.6.0 añade una consulta y dos tipos de resultado a ambos lenguajes. Las llamadas existentes siguen funcionando. Se conservan los campos publicados de OSTF 6.0.0 y el alcance de las versiones preliminares de C++ y Rust.

`readCoreLyricWindow` / `read_core_lyric_window` · `CoreLyricWindow` · `CoreWindowAlignment` · `core-lyric-window`

La consulta lee la Comp guardada en la línea temporal de origen. No admite Clip Choices. El SDK distingue límites de intervalo erróneos, referencias ausentes y presupuestos agotados. La pronunciación y el audio corresponden al motor de canto.

[Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window) · [Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/ja/score.md#lyric-window) · [Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/es/score.md#lyric-window) · [Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/zh/score.md#lyric-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [Título / JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.py)
