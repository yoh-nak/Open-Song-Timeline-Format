<a id="規格とsdkを一緒に管理する方法"></a>
# Mantener juntos la especificación y el SDK

[![English](../../../images/nav/lang-en.svg)](../../en/docs/REPOSITORY_WORKFLOW.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/REPOSITORY_WORKFLOW.ja.md) [![Español](../../../images/nav/lang-es.svg)](REPOSITORY_WORKFLOW.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/REPOSITORY_WORKFLOW.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../REPOSITORY_WORKFLOW.ja.md)



<a id="開始時は1つの作業フォルダー"></a>
## En el comienzo de una operación.

En el comienzo de este proceso, se especifica `spec/`y el SDK. `sdk/` Se divide y se pone en el mismo repositorio. Para tratar los cambios en las especificaciones y los cambios en los muestras de SDK y los materiales que le acompañan como la misma diferencia.

Esto no es una decisión que establezca permanentemente la fecha de publicación del SDK. La versión de SDK es independiente desde el principio, si es necesario. `Open-Song-Timeline-Format-SDK` Puede cortarse en un repositorio diferente. Si se separa, mantenga una revisión exacta de los estándares, el hash del esquema y la tabla de adaptación al lado de SDK y no siempre hace que la versión más actual sea incondicional.

La integración del producto se gestiona en el depósito de uso.

<a id="変更を1つのまとまりにする"></a>
## Cambios en un conjunto.

Por ejemplo, si se encuentra necesario tratar una referencia específica como un error, actualizamos las secciones normales del sujeto, los límites que se pueden exponer en el esquema JSON, la diagnosis de SDK, los ejemplos de entrada correspondientes y el estado de ejecución. No dejes una explicación diferente en los archivos.

Utilice el siguiente registro.

| Los registros | El papel |
|---|---|
| `spec/6.0/DECISIONS.md` | La razón de la decisión, el candidato y la herencia. |
| `registry/specification-plan.json` | Diseño de máquinas estándar para leer. |
| `docs/SDK_COVERAGE_PLAN.md` | 17 Proyectos de implementación del API y el alcance actual |
| `STATUS.json` | Este trabajo en el árbol. |
| [Catálogo de funciones del SDK](../../../../sdk/features/README.es.md) | Estado y alcance de verificación por función |

<a id="過去の資料は元の形で保持する"></a>
## Los documentos anteriores se mantienen en su forma original.

No se edita el ZIP estándar. Avance en el desarrollo. `reference/` También se trata de un documento estándar. Crea nuevas especificaciones en el lado 6.0 y explica dónde cambió de la antigua norma.

Aunque se necesita una corrección de error 5.4 durante el desarrollo, no se trata de reemplazar el ZIP de distribución oficial anterior en este conjunto para eliminar el historial. Recordar el contenido de las modificaciones y sus efectos y decidir separadamente la identificación de las modificaciones necesarias.

<a id="パッケージ管理"></a>
## Gestión del paquete

Gestiona la fuente, las declaraciones de dependencia, los archivos de bloqueo necesarios, las especificaciones y los ejemplos de uso. No incluye la dependencia instalada, el entorno virtual, la salida de la construcción, el césped o la información de autenticación.

Al instalar la conexión de dependencia de TypeScript, el archivo de la versión realmente resuelta se registra en un archivo de bloqueo. En este conjunto no se instalará el paquete de la red, por lo que no se generan resultados de solución que no se obtiene. En Python, se divide la dependencia entre el entorno de desarrollo y la distribución.

<a id="公開の単位"></a>
## Unidad pública.

Los gráficos estándar, los estándares oficiales, la versión de desarrollo SDK y las versiones SDK se diferencian. También es posible publicar una versión de desarrollo SDK que se ocupa de la norma 6.0. No es necesario cambiar el número de formato de OSTF para cada mejora del SDK.

Hasta que se determine la fecha de publicación real, no se explicará el nombre de paquete temporal ni el nombre de repositorio como "reservado" o "publicado oficialmente". La conexión y divulgación a GitHub se cumplen con las instrucciones de los usuarios y las autorizaciones del entorno de uso.

<a id="開発再開時に読む順番"></a>
## La lectura en el momento de reinicio.

Instrucciones de usuario actuales,`AGENTS.md`、`STATUS.json`，el catálogo de funciones, el hito pertinente y las secciones normativas aplicables. Revisa los cambios y el trabajo en curso antes de continuar con la siguiente tarea pendiente.
