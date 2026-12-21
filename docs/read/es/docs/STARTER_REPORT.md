<a id="ostf-6-codex開始セット--作成報告"></a>
# Informe sobre el kit de desarrollo inicial de OSTF 6

[![English](../../../images/nav/lang-en.svg)](../../en/docs/STARTER_REPORT.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/STARTER_REPORT.md) [![Español](../../../images/nav/lang-es.svg)](STARTER_REPORT.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/STARTER_REPORT.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../STARTER_REPORT.md)



**Starter 0.1.0 · 2026-11-26 · Inicio de desarrollo**

<a id="完成した範囲"></a>
## El alcance terminado.

Este conjunto es una fórmula de traslado para el desarrollo continuo de los especificaciones de OSTF 6.0 y SDK en el Código. Creó el original 5.4 distribuciones, 6.0 desarrolladores, orden de ejecución, la pequeña fuente real de TypeScript/Python, instrucciones de proyecto, prompt inicial y reinicio, y herramientas auxiliares.

No se ha creado especificaciones oficiales de 6.0, esquemas nativos de 6.0, SDK completos, repositorios GitHub publicados. La versión objetivo es 6.0.0, y el SDK es 0.1.0-dev.0 independiente (Python tabla 0.1.0.dev0) .

<a id="同梱資料"></a>
## El mismo material.

| Objetos | Contenido |
|---|---|
| Normas de estándares | 5.4.0 distribuido oficial ZIP, manteniendo el original de 6.177.555 bytes |
| 5.4 En el interior | 89 archivos, 19 esquemas actuales, 44 esquemas, 30 capítulos en japonés, manual integrado, 13 ejemplos actuales, material de versión anterior |
| Diseño de 6.0 | Carta, arquitectura, compatibilidad y transición, compatibilidad y gestión de ediciones, 11 registros de juicio |
| Indice de diseño máquino de lectura. | 19 Identificador de esquema exacto de la familia actual, versión hash, significado heredado, candidato de juicio |
| SDK | TypeScript y Python con un ByteSequence, identidad de bytes, copia de rango, diagnóstico local |
| Archivo de API | Referencias de API en forma de paro y 17 concept API para todos los planes no implementados y de paso |
| El uso de los materiales de confirmación. | Exemplos de uso de dos idiomas, vector de trabajo común, pruebas no realizadas para desarrollo posterior |
| Documentación para Codex | AGENTS.md, los pasos de inicio de Windows, los promptos de inicio y reinicio, los planes de desarrollo, los registros de progreso |
| herramientas de ayuda | 5.4 Despliegue establecido, la creación de ZIP de fuente |

<a id="最初の実装"></a>
## Primera implementación.

Preparar los materiales de un paquete con M0 y comenzar con la descarga, el mantenimiento y la escritura de 5.4 Core con especificaciones oficiales en M1. Avance hasta el Manifest y el mantenimiento de los activos de OSTFP, y se extiende a la prueba de significado, edición limitada, Lite y intercambio. Las modificaciones necesarias en 6.0 se consideran simultáneamente y se deciden sobre la base de los estándares originales y I/O específicos.

La transición a una línea de letras de 6.0, la declaración de cumplimiento de todas las lenguas, todos los DSP y todas las funciones de AI, y la suposición de estruturas Studio no confirmadas no están incluidas en el plan. El nombre se mantiene en Open Song Timeline Format.

<a id="実行したことしていないこと"></a>
## Lo que no ha hecho o que no ha hecho.

Se ha hecho la lectura de los materiales habituales, la creación de escritos y fuentes, la obtención de información de identificación de bytes del ZIP original y el archivo, la lista de archivos, la verificación y la distribución de ZIP. Estos son los procesos de distribución.

No se realizó la instalación de paquetes dependientes, el edificio SDK, la prueba de tipo, la verificación del esquema, la prueba de unidad y integración, la ejecución de casos de uso, la ejecución de servicios de intercambio DSP y AI, la integración de estudio o la prueba de interoperabilidad. La herramienta bootstrap no está disponible en este folleto de inicio. Los resultados que no se realizan no son de éxito.

Todos los 17 conceptos API de SDK no están implementados. La fuente actual es una pequeña base común de la propiedad, identidad y alcance de las líneas bajas originales, y no es un API completo para descargar Core o OSTFP.

<a id="配布と保存"></a>
## Distribución y conservación.

En el ZIP. `OSTF6_Codex_Starter/` Hay una familia de Folders. Despliegue y coloca el folleto que contiene AGENTS.md como objeto del Código. La lista exacta de los archivos y el número de [FILE_INDEX.md](../FILE_INDEX.md) Estoy en.

5.4 ZIP está equipado como un archivo externo y 89 archivos internos en la preparación inicial. `reference/ostf-5.4.0/` y se desarrolla. No hay conexiones de dependencia y salida de construcción. No se establece un límite máximo de 100 archivos de desarrollo SDK.

SHA256SUMS.txt excluye su propio hash con la información de identificación de byte de la fuente que se encuentra en este ZIP distribuido. Cuando se crea una nueva distribución de fuentes, se genera de nuevo en package_source.py.

No se publican inicializaciones de Git, conexiones remotas, comité push, GitHub Releases o npm/PyPI. Los archivos anteriores 5.4 y OSTF Studio no han sido modificados.

<a id="利用先"></a>
## Utilice primero

Comenzar con:[START_HERE.ja.md](../START_HERE.ja.md)

La primera instrucción:[START_CODEX.ja.txt](../../../../prompts/START_CODEX.ja.txt)

Plan de desarrollo:[DEVELOPMENT_PLAN.ja.md](DEVELOPMENT_PLAN.ja.md)

El progreso:[STATUS.json](../../../../STATUS.json)y[Catálogo de funciones del SDK](../../../../sdk/features/README.es.md)
