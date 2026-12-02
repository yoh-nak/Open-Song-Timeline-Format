# Usar OSTF en un DAW sin integración OSTF

[![English](../../images/nav/lang-en.svg)](../en/external-ostf.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/external-ostf.md) [![Español](../../images/nav/lang-es.svg)](../es/external-ostf.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/external-ostf.md)

Un instrumento vocal y otro plugin ilustran cómo abrir, compartir y guardar una canción.

<a id="open"></a>

## El plugin abre OSTF y envía audio al mezclador

![El instrumento abre un archivo OSTF externo y envía su voz al DAW](../../images/external-ostf/es/open.svg)

Selecciona un archivo externo `.ostf` o `.ostfp` en el instrumento vocal. El plugin interpreta la melodía y la letra que admite su importador y entrega audio al DAW. Si otro plugin abre el mismo archivo por su cuenta, trabaja con su propio estado.

<a id="share"></a>

## Dos plugins siguen la misma revisión

![Dos plugins comparten revisiones y deshacen cambios mediante un gestor](../../images/external-ostf/es/share.svg)

Si ambos plugins se unen al mismo gestor elegido por el usuario, comparten una canción. Cuando A edita la letra, el gestor confirma la revisión y B vuelve a leer la vista autorizada. Una propuesta antigua se rechaza. Deshacer genera otra revisión.

<a id="save"></a>

## Guardar el proyecto del DAW y el archivo OSTF

![El gestor detiene la sobrescritura si hay cambios externos](../../images/external-ostf/es/save.svg)

Guardar el proyecto en el DAW y guardar OSTF son operaciones distintas. En una sesión compartida, el gestor guarda OSTF. Si el destino cambió externamente, se detiene la sobrescritura y se puede exportar el estado de trabajo a otro destino.

Los diagramas describen el borrador. Los ejemplos del SDK comprueban un gestor dentro de un proceso y un conflicto de guardado en SQLite. Quedan por verificar VST3/M4L, la comunicación entre productos y la sustitución condicional de archivos.

[Borrador de interoperabilidad](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [Ejemplos del SDK](../../../examples/sdk/daw-extensions/README.md#manage-an-external-session) · [Visión general de OSTF](../../OVERVIEW.es.md)
