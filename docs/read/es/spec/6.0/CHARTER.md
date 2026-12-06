<a id="ostf-60-開発憲章--development-charter"></a>
# Principios de desarrollo de OSTF 6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/CHARTER.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/CHARTER.md) [![Español](../../../../images/nav/lang-es.svg)](CHARTER.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/CHARTER.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/CHARTER.md)



**Status: Carta de desarrollo y propuesta de trabajo · Objetivo: 6.0.0 · Inicio: 0.1.0 · 2026-11-26**

<a id="現在の60候補を実装する際の参照順"></a>
## Se trata de una lista de candidatos 6.0 actuales.

El formato de almacenamiento de los candidatos es solo Core. `6.0.0` y el Manifiesto de OSTFP, que incluye el resultado de la misma versión. `2.0.0` Objetivo a su objeto. Para confirmar la estructura y el significado, consulte los siguientes materiales de acuerdo con la versión y la operación.

| Objetivo | Ver primero |
|---|---|
| 5.4 Reglas de la herencia y el alcance de los candidatos | [6.0 Reglas de aplicación de los candidatos](NATIVE_MIGRATION_DRAFT.md#60候補の規範の適用順) |
| Edición de los documentos activos Core Manifest. | [La transferencia del libro](../../../../../registry/native-migration-draft-1.json) |
| Creación y distribución de esquemas de referencia offline. | [Esquema Bandera](DRAFT_SCHEMA_BUNDLE.md) |
| Proyección, pérdida y historia de almacenamiento en la versión anterior | [Transición y compatibilidad.](COMPATIBILITY_AND_MIGRATION.md) |
| Proba de conformidad y alcance de la aplicación de la forma de candidato | [Compatibilidad y gestión de la versión.](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) · [SGD alcanza](../../../../../sdk/SCOPE.json) |

Las versiones del espacio de nombre y de función adoptadas en 6.0 se encuentran en el registro de transición. En la preparación de la emisión, el esquema de embalaje se envuelve offline y se verifica el entorno en el que el SDK muestra su respuesta. Las líneas de trabajo de la distribución se cumplen en el momento de la publicación oficial.

<a id="1-このセットで開始すること"></a>
## Comenzar con este conjunto.

OSTF（**Canciones de la canción Timeline Format**Comenzar el desarrollo de los estándares, SDK de referencia y materiales que se cultivan paralelamente. 5.4 Conservarlo como un estándar sin modificar las distribuciones oficiales y implementar primero un SDK de la gama que realmente se puede gestionar. Los problemas concretos obtenidos por la implementación se reflejan en el proyecto de estándar 6.0.

Este grupo de documentos **6.0 Diseño de materiales para el inicio del desarrollo**Y es. No se declara un formato de datos oficial 6.0, SDK completado o certificado de conformidad ejecutado. 6.0.0 es una versión de la norma de meta y está disponible. `.ostf` y `version` No es una instrucción para cambiar.

<a id="2-ユーザーの依頼から確定している目標"></a>
## Objetivos determinados por la solicitud del usuario.

- Ofrece un formato de archivos específico que puede comenzar el desarrollo continuo con Codex.
- 5.4 El significado de la música, producción, producción y intercambio se trata como objeto heredario.
- Configuración que puede rastrear los cambios de estándar, SDK, manual, referencia y la relación de muestras.
- Diferenciar los resultados, las declaraciones de capacidades, el alcance no implementado y los registros de ejecución.
- Esta estrella no realiza ediciones, pruebas, verificaciones de esquema, procesamiento de sonido o generación de inteligencia artificial.

La prioridad del lenguaje de desarrollo, la composición de los registros y el cambio de formato de 6.0 se han especificado en este conjunto.**La política inicial de implementación.**Y es. No se interpretará que el usuario haya identificado individualmente hasta los identificadores nativos, números de perfil o cambios de formato no compatibles.

<a id="3-初期の実装方針"></a>
## 3 La política inicial de implementación

Inicio Un espacio de trabajo. `spec/` y `sdk/` Dejo lo . Implementa un pequeño proceso común en TypeScript/JavaScript y Python para compartir las mismas entradas y los resultados esperados. La versión de SDK se independiza de la versión estándar. Los estándares y los contratos públicos de SDK se definen por los requisitos comunes del producto. Las API y los códigos integrados de los productos son gestionados por cada producto.

La primera implementación se refiere a la forma exacta existente de 5.4. Descargar, mantener los datos originales, hacer referencia en el paquete y resolver los activos, y avanzar hacia la edición limitada y la conversión Lite. 5.4 No se extiende el problema que solo se soluciona mediante la implementación a la modificación del formato 6.0.

C++, Rust, DSP ejecutados, gerar backend, dibujos de espectro y convertidores de formato externo son una etapa de expansión independiente. El idioma, la UI, el motor de voz y la configuración de la banda sonora serán determinados por cada host.

<a id="4-継承の意味"></a>
## 4 Significado de la herencia

El objetivo de desarrollo "hereder todas las funciones" es no eliminar o reinterpretar indefinidamente los registros de significados, propietarios, referencias, tiempo, poderes y pérdidas de los datos de 5.4. No significa que el primer SDK pueda ejecutar todo.

La grabación, conservación, edición, dibujo, renderización de voz y producción son diferentes capacidades. A pesar de que hay datos relacionados con el sonido y las notas, no se obtiene automáticamente un motor que desempeña una separación completa de la fuente de sonido mixta o una edición independiente de pitch. También se distingue el sonido almacenado, el estado de re-síntese, el plan de edición y los resultados de reproducción calculados.

19 de la actualidad, los esclavos. [ARCHITECTURE.md](ARCHITECTURE.md) y [Título: JSON PLAN](../../../../../registry/specification-plan.json) Se registran individualmente.

<a id="5-60-で整理する論点"></a>
## 5.6 El tema que se plantea

| El argumento | La política del momento de comienzo | Confianza de lo preciso. |
|---|---|---|
| Ordenar los documentos normales. | Se trata de una regla heredada y de una prioridad. | Artículos anteriores y nuevas disposiciones. |
| Profiles y dependencias | Combinación de la familia/versión exacta. | Diagnóstico de dependencia, lectura y escritura. |
| El contrato SDK | 17 puntos de entrada existentes se asignan a la gama de implementación. | API real, alcance de respuesta, I/O específico |
| ID, referencia y número. | Mantener el significado actual y registrar los puntos de implementación descuidados. | Pequeñas entradas de reproducción que muestran pérdida de impacto y precisión. |
| La versión antigua se traslada. | Convertir la dirección y el alcance de la transformación. | Tabla de conversión, informes de pérdida, almacenamiento de datos originales |
| Gestión de expansión | Conocer las políticas que permiten mantener la información desconocida y el tratamiento de las funciones necesarias. | Nombre del espacio, dependencia y tiempo desconocido. |
| Formato nativo de 6.0 | La necesidad se evalúa por la implementación. | No compatibles, métodos de transición, todos los propietarios afectados |

Sólo trasladar a Codex, crear SDK y redigir documentos no requiere cambios no compatibles en el formato de almacenamiento. 6.0 ¿Cuál es el formato de la modificación? [DECISIONS.md](DECISIONS.md) y se trata.

<a id="6-最初に完成させる縦の実装範囲"></a>
## 6.El primer paso que hay que hacer es completar la

1. 5.4 Arquivos que se incluyen. `tools/bootstrap_baseline.py` En el caso de que se envíen direcciones de referencia.
2. Identificar los documentos y paquetes precisos 5.4 e implementar las rutas de descarga que devuelven las líneas bajas originales y el diagnóstico.
3. Mantener sin dejar información no interpretada, y en los viajes no editados, se crea un camino para devolver los documentos originales y los activos.
4. Examinar las relaciones, números y dependencias dentro de la gama de ejecución y distinguir el diagnóstico de la estructura y el significado.
5. En una edición limitada, se conecta a la gama de cambios, el estado de estándar, la actualización del hash de referencia y el mantenimiento de datos no relacionados.
6. Implementar una reducción para reportar el estricto desarrollo y pérdidas de Lite y conectarlos a una muestra común.

Estas son las unidades de trabajo futuras y no una lista de funciones que se ejecuten en este starter. En el futuro, las pruebas se limitarán a la misma unidad. Si no se realiza, explicará la situación.

<a id="7-成果物の関係"></a>
## 7 La relación de los resultados

Los diseños de estándares, esquemas, SDK, listas de capacidades, muestras y materiales API representan los mismos cambios desde diferentes perspectivas. Cuando se encuentra una deficiencia en SDK, primero verifique si las reglas estándar ya existen. Si hay un error de implementación, corregir el SDK y hacer un proyecto de cambio si necesita añadir significado.

No se trata de una ruta corta que destruye el modelo de datos, API que existe solo con los nombres, valores de éxito vacíos, y la exhibición de resultados no ejecutados. La realización de los documentos, la existencia de la implementación y la confirmación de las operaciones se registran por separado.

<a id="8-開発時に維持する境界"></a>
## 8.- Mantener los límites durante el desarrollo.

- 5.4 No cambia el archivo, Schema ID o el registro de resultados de la versión anterior.
- El nombre de los datos de la música, el nombre del modelo y la barra de letras URI no generan autorizaciones de ejecución de los anfitriones.
- `.ostfp` Sólo leer y no comenzar la adquisición de plugins, modelos, códigos arbitrarios, redes.
- El éxito de la versión anterior no se expresa como el éxito de la reproducción sonora o de la conversión completa.
- Las decisiones formales de 6.0 se declaran objeto y se reflejan en los nuevos documentos oficiales y registros de transición.

No se pueden establecer nuevos procedimientos de aprobación. Las decisiones de desarrollo habituales se registran y avanzan, respetando las instrucciones del usuario y los poderes del entorno de ejecución.

<a id="9-次に読む資料"></a>
## 9 El siguiente documento que leeremos

[ARCHITECTURE.md](ARCHITECTURE.md) La herencia y la responsabilidad,[COMPATIBILITY_AND_MIGRATION.md](COMPATIBILITY_AND_MIGRATION.md) Se trata de la versión antigua,[CONFORMANCE_AND_VERSIONING.md](CONFORMANCE_AND_VERSIONING.md) La capacidad y el alcance de la publicidad,[DECISIONS.md](DECISIONS.md) Definición de los inconvenientes.

5.4 En este caso, la norma se aplica a los [SPECIFICATION.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SPECIFICATION.md)、[SDK_CONTRACT.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)、[COMPLETE_MANUAL.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.md) Ver la referencia. No existen estos enlaces antes de su desarrollo.
