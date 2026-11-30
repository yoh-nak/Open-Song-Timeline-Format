# Referencia ilustrada de la API de OSTF

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[Elige un SDK para tu aplicación y prueba los ejemplos de C++ y Rust](../../docs/OVERVIEW.es.md#choose-sdk)

Elige una tarea musical o el lenguaje con el que trabajas. Cada entrada explica cuándo usar la API, qué se obtiene y cómo llamarla. El mapa indica a qué parte de OSTF pertenece cada operación. [Mapa de OSTF](../../docs/OVERVIEW.es.md)

## Lenguajes de programación

| Lenguaje | Alcance |
|---|---|
| [TypeScript](../../docs/read/es/sdk/reference/typescript/README.md) | Funciones, clases, tipos y constantes públicos, y la ruta de SQLite. |
| [JavaScript](../../docs/read/es/sdk/reference/javascript/README.md) | Nombres exportados por los módulos ES en tiempo de ejecución. |
| [Python](../../docs/read/es/sdk/reference/python/README.md) | Nombres de `ostf_sdk.__all__` y miembros declarados por las clases públicas. |
| [C++](../../docs/read/es/sdk/reference/cpp/README.md) | Cabeceras preliminares y el borrador opcional de descubrimiento VST3. |
| [Rust](../../docs/read/es/sdk/reference/rust/README.md) | Elementos públicos, reexportaciones y métodos inherentes del crate preliminar. |

<a id="how-to-use-the-reference"></a>

## Buscar por tarea

- [Buscar las notas que suenan en una selección](../../docs/read/es/sdk/reference/python/score.md#read_core_note_window)
- [Identificar la toma que suena en una repetición](../../docs/read/es/sdk/reference/python/score.md#read_core_visit_note_window)
- [Dividir una nota sostenida en dos ataques con un silencio](../../docs/read/es/sdk/reference/typescript/tools.md#writedraftcorenotesplits)
- [Cambiar el acento de las notas seleccionadas](../../docs/read/es/sdk/reference/javascript/tools.md#writedraftcorenotevelocities)
- [Consultar el valor de una curva de expresión](../../docs/read/es/sdk/reference/python/audio.md#sample_expression_source_lane)
- [Proponer una velocidad MIDI a partir de la expresión](../../docs/read/es/sdk/reference/python/audio.md#interpret_expression_velocity)
- [Mostrar cuánto duran dos pulsos con un cambio de tempo](../../docs/read/es/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds)
- [Situar los acordes en la línea de tiempo](../../docs/read/es/sdk/reference/cpp/archive.md#ostfharmonyspan)
- [Expandir una canción Lite a una partitura](../../docs/read/es/sdk/reference/python/migrate.md#expand_lite)
- [Aplicar ganancia y retardo compatibles a PCM](../../docs/read/es/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="譜面の選択範囲を読む例"></a>

## ¿Qué notas suenan en la selección?

Selecciona desde el tick 360 hasta el 600, sin incluirlo, en un piano roll de 480 PPQ. La melodía empieza antes de la selección y termina después. El resultado conserva su inicio y duración originales. El último evento rítmico usa la ranura de percusión `brush` en lugar de una altura.

![Melodía y percusión que se solapan con el intervalo](../../docs/images/api/es/core-note-window.svg)

[TypeScript](../../docs/read/es/sdk/reference/typescript/score.md#readcorenotewindow) · [JavaScript](../../docs/read/es/sdk/reference/javascript/score.md#readcorenotewindow) · [Python](../../docs/read/es/sdk/reference/python/score.md#read_core_note_window) · [Repetición con una pista en silencio](../../docs/guides/es/score.md#visit-parts)

`Draft` y `Candidate` forman parte de los nombres públicos. Consulta el contrato de cada operación para conocer las versiones, los límites y los diagnósticos.

[Contratos por operación](../../docs/read/es/sdk/API_REFERENCE.md) · [Instalar el SDK](../../docs/guides/es/start.md) · [Alcance](../../docs/read/es/docs/SDK_COVERAGE_PLAN.md) · [Especificación y campos](../../docs/read/es/docs/SPECIFICATION.md)
