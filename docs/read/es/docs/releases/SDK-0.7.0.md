# OSTF SDK 0.7.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.7.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.7.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.7.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.7.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.7.0.md)



En «Sa», la cantante inicia la s antes del primer pulso del estribillo. El clip empieza en el tick 3840. La s se adelanta 120 ticks y ocupa 3720–3880. La vocal a ocupa 3880–4440.

El SDK 0.7.0 añade una consulta de fonemas y un tipo de evento en ambos lenguajes. Los archivos y las llamadas existentes no requieren migración. OSTF 6.0.0 y las versiones preliminares de C++ y Rust conservan su alcance publicado.

Los eventos se ordenan por su inicio. En un mismo tick, todos deben indicar órdenes distintos si alguno los indica. Si todos omiten el orden, se conserva la secuencia del archivo para mostrarla y el orden de pronunciación queda indeterminado. Sin eventos temporizados se recibe una lista vacía, aunque la letra tenga pronunciación escrita.

`readCorePhonemeWindow` · `read_core_phoneme_window` · `CoreWindowPhoneme` · `core-phoneme-window`

[EN](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/en/score.md#phoneme-window) · [JA](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/ja/score.md#phoneme-window) · [ES](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/es/score.md#phoneme-window) · [ZH](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/zh/score.md#phoneme-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/sdk/API_REFERENCE.md#read-the-consonant-before-a-note) · [JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.py)
