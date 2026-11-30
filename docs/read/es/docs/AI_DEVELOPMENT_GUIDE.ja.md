<a id="ai開発ツールでostf対応dawostf-toolsを作る"></a>
# Crear DAW y OSTF Tools con asistentes de programación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![Español](../../../images/nav/lang-es.svg)](AI_DEVELOPMENT_GUIDE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/AI_DEVELOPMENT_GUIDE.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../AI_DEVELOPMENT_GUIDE.ja.md)



Se trata de una entrada para el desarrollo con Codex y Claude Code. Para los ejemplos de desarrollo de DAW y la herramienta, consulte las especificaciones del mismo repositorio OSTF, SDK, muestras y pruebas de conformidad. Los códigos de OSTF Tools para los plugins también se manejan con el SDK de este repositorio.

**OSTF 6.0.0／SDK 0.1.0** Se puede usar en GitHub Releases. Abre la puntuación de 4 bar y verifique las API y la salida que utiliza. [Imágenes de Instalación.](../../../guides/es/start.md) · [El Código Codex y el Código Claude.](../../../guides/es/build.md)

<a id="1-作りたいものを選ぶ"></a>
## 1 – Elegir lo que deseas hacer.

| Objetivo | Lo que hacemos primero. | La primera verificación. |
|---|---|---|
| OSTF y DAW Editor. | Abre el núcleo para mostrar PPQ, Track y Notas. A continuación, lea los resultados de OSTFP y los activos locales. | Se abre el caso de 5.4.0. Asegúrese de que el trabajo original coincide con el almacenamiento no editado. |
| OSTF Tools de la empresa. | Consulte el IID común de VST3 para los exámenes y negocia las operaciones de velocity para la nota opcional. | Verificar la detección de las herramientas correspondientes, excepto en los casos de falta de funcionalidad necesaria, verificación de los cambios recibidos. |
| Plugin de OSTF Tools | El ejemplo de prueba C++ de SDK se vuelve al punto de partida y selecciona la propuesta de velocity de la nota. | Tenta obtener las recomendaciones y los descubrimientos en el mínimo de Windows Host y asegúrese de que no cambia la nota no seleccionada después de guardar. |

Los motores de voz, reproducción, pantalla y Undo de DAW se implementan en el lado de la aplicación. El rango de uso de OSTF SDK es la lectura y verificación de los archivos, la preparación del candidato de edición, el contrato de host y las herramientas. [SGD alcanza](SDK_COVERAGE_PLAN.md) · [Proyecto de OSTF Tools](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<a id="2-ソースから始める"></a>
## Comienza con la salsa.

1. Abre el repositorio de los trabajos con la herramienta de desarrollo de la AI y ver el manual del proyecto y la revisión de la OSTF que utiliza.
2. Prepara el TypeScript o Python en los pasos del manual de desarrolladores de SDK y ejecuta el ejemplo de lectura de Core. Para crear VST3, construye un módulo anónimo y un mínimo de host en el procedimiento de C++.
3. Deja el comando ejecutado, la versión de SDK, el formato de archivo objeto y los resultados confirmados en el registro de creación.

[Manual de desarrolladores SDK](../sdk/DEVELOPER_GUIDE.ja.md) · [Ejemplo de SDK](../../../../examples/sdk) · [Construcción y prueba de C++ VST3](../sdk/cpp/README.md)

<a id="3-ai開発ツールに渡す作業依頼の例"></a>
## 3 . Exemplos de solicitud de trabajo para el desarrollo de herramientas.

En primer lugar, si se entregan los objetivos, los archivos de entrada y las condiciones de conciliación, es más fácil combinar el rango de implementación y verificación. Por favor, ajuste el texto a su proyecto.

<a id="dawエディターの場合"></a>
### En el caso de los editores.

> Verifique las versiones de OSTF y los compromisos de SDK que utiliza y lea las instrucciones del proyecto objeto, el alcance de respuesta de OSTF y las referencias de API SDK. En primer lugar, abre el Core de 5.4.0 y muestra PPQ, Track y Notas. A continuación, vea el resultado de la OSTFP y verifique las referencias a los activos locales. Para la lectura y el almacenamiento no editado, grabar el ejemplo utilizado y los resultados de la SHA-256 de la colocación.

<a id="ostf-toolsの場合"></a>
### En el caso de OSTF Tools.

> Lea el proyecto de OSTF Tools y los 3 ejemplos de VST anónimos de C++ SDK. Añade 10 a la velocidad de la nota de selección y crea una herramienta que limite en 127. Mantenga las notas que no están configuradas con velocity y incluya sólo las notas que cambian los valores en una sugerencia clara. Verifique el descubrimiento de IID y la obtención de sugerencias en el host mínimo y verifica los valores y las opciones en el lado del host y luego conserve. Asegúrese de que el valor de la nota fuera de la opción es el mismo después de la reincorporación.

El tratamiento de velocity es un comportamiento para el material de enseñanza. La modificación, la permanencia y el Undo serán responsables por el anfitrión. [SDK API Referencia](../sdk/API_REFERENCE.md)

<a id="実装を試す"></a>
## Probar la implementación.

En Codex o Claude Code, se puede crear una herramienta para mostrar el inicio y fin de Tick de la misma letra Lite. En la práctica hay tres casos de solicitud, puntuación original, copia modificada y entrada incorrecta y resultados esperados. [El desarrollo de la AI.](../../../guides/es/build.md) · [Objetivo de realización y verificación.](../../../guides/es/start.md#choose)
