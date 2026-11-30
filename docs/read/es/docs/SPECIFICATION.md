<a id="open-song-timeline-format--specification--規格案内"></a>
# Especificaciones de Open Song Timeline Format

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SPECIFICATION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SPECIFICATION.md) [![Español](../../../images/nav/lang-es.svg)](SPECIFICATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SPECIFICATION.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../SPECIFICATION.md)



[Leer la consonante que precede a una nota](../../../guides/es/score.md#phoneme-window) · [Leer la letra de un pasaje vocal](../../../guides/es/score.md#lyric-window)

[Mapa del ecosistema OSTF](../../../OVERVIEW.es.md)

**Edición oficial vigente · [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md)**

OSTF 6.0 incluye los cambios adoptados en esta edición y las reglas heredadas de OSTF 5.4. [Cambios de OSTF 6.0 y reglas heredadas de 5.4](../../../OVERVIEW.es.md#edition-and-file-versions)

El orden de reproducción de los Visit de Core y las elecciones fijas o silenciosas por pista siguen la decisión D6-104 publicada en 6.0.0 y las reglas heredadas de Performance Plan. El ejemplo del SDK 0.5.0 muestra la diferencia entre dos pasadas de la misma canción. [Normas y dibujos de juego.](../../../guides/es/score.md#visit-parts)

| Objetivo | Recurso |
|---|---|
| Leer la norma | [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md) explica las cláusulas adoptadas, la prioridad de las fuentes y cómo interpretarlas al implementar. |
| Consultar los campos sin conexión | [Descarga la especificación en ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip), extráela y abre `reference/index.html` para consultar las definiciones y restricciones. |
| Consultar las reglas heredadas de 5.4 | [Compatibilidad de 19 familias](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [Manual integrado de 5.4](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.md) · [Manual en japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.ja.md) · [Índice de parámetros de 5.4](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/PARAMETER_REFERENCE.md) |
| Abrir archivos reales | [Canciones, proyectos y audio de muestra](../examples/README.md) |
| Implementar con el SDK | [SDK por lenguaje](../sdk/README.md) · [API públicas](../sdk/API_REFERENCE.md) · [Operaciones admitidas](SDK_COVERAGE_PLAN.md) |

Para leer sin conexión los capítulos heredados, extrae la [distribución fijada de 5.4](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip) y abre `docs/SPECIFICATION.md`. Aplica las modificaciones indicadas en la especificación 6.0.0. La norma y el SDK tienen versiones independientes.

El ZIP original de 5.4 contiene los capítulos heredados. La norma 6.0.0 indica los cambios de estructura y significado. La tabla de cobertura detalla las operaciones disponibles en cada SDK.
