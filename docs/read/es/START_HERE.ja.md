<a id="ostf-60をcodexで開始する手順"></a>
# Primeros pasos en el desarrollo de OSTF

[![English](../../images/nav/lang-en.svg)](../en/START_HERE.ja.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/START_HERE.ja.md) [![Español](../../images/nav/lang-es.svg)](START_HERE.ja.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/START_HERE.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../START_HERE.ja.md)



En este repositorio. `develop` Desarrollar el estándar 6.0 y SDK. La primera vez que lo lee.[Normas del texto](spec/6.0/SPECIFICATION.md)、[Introducción de imágenes de SDK.](../../guides/es/start.md)y[El desarrollo que usamos.](../../guides/es/build.md)、[Catálogo de funciones del SDK](../../../sdk/features/README.es.md)Por favor abríaslo. A continuación se muestran los procedimientos para el inicio de la fase de lanzamiento.

<a id="1-zipを展開する"></a>
## 1 . Desarrollar el ZIP

En el Explorer de Windows, recibió `OSTF6_Codex_Starter_0.1.0.zip` “Todo se desarrolla”.

Después de su desarrollo,`AGENTS.md`、`README.md`、`START_HERE.ja.md`、`sdk`、`spec` Está directamente dentro. **OSTF6_Codex_Starter** Póngase en contacto con el desarrollo de los folletos. En el interior `baseline` No te preocupes por las cartas virtuales que están abiertas por ZIP.

La aplicación del usuario se desarrolla en otro folleto.

<a id="2-codexの作業対象にする"></a>
## 2 . Se trata de trabajar con el Codex.

En el código en uso, se abre el folleto anterior como objeto de proyecto/trabajo local. El nombre del botón en la pantalla varía según el cliente que utiliza.

Desde el principio, no se requiere una conexión de GitHub. Si se coloca en el clono de repositorios ya creados, ver la diferencia con los archivos existentes y incorporarlos. `.git` No sustituya el trabajo de los usuarios.

Este conjunto no incluye información de autenticación, configuraciones de entorno personal, especificaciones de modelo, configuraciones de evasión de aprobación, ni configuraciones para cambiar las autorizaciones de ejecución.

<a id="3-最初の指示文を貼り付ける"></a>
## 3.- Toma las primeras instrucciones.

[Páginas en la categoría: START_CODEX.ja.txt](../../../prompts/START_CODEX.ja.txt) Entra el texto completo en el código.

Esta guía no sólo lea los documentos y devuelve el plan, sino que va a avanzar hasta la primera implementación del SDK. Las condiciones añadidas por los usuarios, las restricciones del entorno de desarrollo y las instrucciones actuales siguen siendo prioridades.

La instrucción incluye la siguiente preparación inicial.

```powershell
python tools/bootstrap_baseline.py
```

En Windows `python` Si no está disponible, hay Python lancer. `py -3 tools/bootstrap_baseline.py` Pero el mismo tratamiento. En macOS/Linux, el entorno es muy `python3` Yo lo utilizo. Esta herramienta es un proceso de implementación local que se supone en Python 3.11 o más y no obtiene estándares de la red.

Los datos estándares `reference/ostf-5.4.0/` Se va a desarrollar. Si el mismo material ya está disponible, se reutilizará y si el contenido es diferente, se detendrá sin escribir. Este es un proceso para no confundir el referente y no es una verificación de funcionamiento de la OSTF.

<a id="4-最初に進める開発"></a>
## 4 El desarrollo primero.

El primer objetivo es la lectura, el mantenimiento y la escritura utilizando las especificaciones oficiales de 5.4.

- Lea los documentos de Core y conserve los datos originales, incluidos los contenidos que no responden.
- Descargar la composición y los activos de OSTFP en el alcance del límite superior explicado.
- Escribe sin perder el bit original de los datos no modificados.
- Extranjero de la respuesta, la falta de referencia, la falta de activos, etc. se diferencia de éxito y de vuelta.
- En TypeScript y Python, el significado y la falla de la misma entrada se ajustan.

En esta etapa, no es necesario hacer una síntesis sonora, DSP, hasta la conversión óptica completa. El orden detallado. [Plan de desarrollo](docs/DEVELOPMENT_PLAN.ja.md) Estoy en.

<a id="5-開発を再開するとき"></a>
## 5. cuando se vuelve a desarrollar.

[Páginas en la categoría: CODEX.ja.txt](../../../prompts/RESUME_CODEX.ja.txt) describe cómo reanudar el trabajo. Actualiza el estado del SDK en el [Catálogo de funciones del SDK](../../../sdk/features/README.es.md) cuando cambie la disponibilidad. Retoma el trabajo a partir de los archivos y cambios reales, junto con el contexto del chat.

<a id="6-規格とsdkの番号"></a>
## Normas y números de SDK

| Objetivo | estado inicial. |
|---|---|
| Normas del heredero. | OSTF 5.4.0 |
| Normas Objetivos | OSTF 6.0.0 Desarrollo Drafto |
| Este comienzo se | 0.1.0 |
| Título SDK | 0.1.0-dev.0 |
| El Python SDK | 0.1.0.dev0 (en formato Python se describe la misma versión de desarrollo) |

Los identificadores de archivo oficiales y los números de perfil de 6.0 aún no se emiten en este momento. No es necesario modificar el SDK solo para aumentar el número de estándar.

<a id="7-githubへ配置する場合"></a>
## 7 . Si se encuentra en GitHub.

Para el desarrollo continuo. `Open-Song-Timeline-Format` Puedes usar un repositorio sin número. Los registros 5.4 existentes permanecerán como historias. El SDK `sdk/` Puedes dejarlo y separarlo después de que sea necesario.

En la administración de fuentes, el contenido de este folleto se encuentra en estado de despliegue. También se puede publicar el ZIP para la entrega como un anexo. Después de la implementación del ZIP, se `tools/package_source.py` Puede ser creado.

```powershell
python tools/package_source.py
```

La salida antes. `artifacts/` Y es. Este comando solo hace el paquete de la fuente, no se envía a GitHub, se crea una etiqueta o se publica en npm/PyPI. Al hacer una publicación oficial, póngase en contacto con el Código para especificar el registro y la versión que se publicará.

<a id="8-検証の扱い"></a>
## 8 – Tratamiento de las verificaciones

En el momento de la creación de este conjunto, no se realizó el test de tipo de construcción de SDK, la ejecución de DSP y la ejecución de AI. Los comandos y ejemplos de pruebas dentro del SDK se registran para su uso en desarrollo posterior.

En el desarrollo posterior, se verifica de acuerdo con las instrucciones del usuario en ese momento. Si hay instrucciones que no deben ser verificadas, no registre el rango perdido y no escriba que ha sido probado. La disponibilidad pública de los estándares y el estado de implementación y verificación del SDK se registran por separado.
