<a id="ostf-60-互換性移行の開発方針"></a>
# Compatibilidad y migración

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) [![Español](../../../../images/nav/lang-es.svg)](COMPATIBILITY_AND_MIGRATION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)



**estado** Trabajo de draft. El alcance de la prueba y la verificación [Contrato de transición nativa.](NATIVE_MIGRATION_DRAFT.md) y [Esquema de prueba y 5.4 condiciones de herencia](DRAFT_SCHEMA_BUNDLE.md) Ver el .

<a id="単体liteの拡張子developで採用した改訂"></a>
## Extensión de los archivos Lite independientes (enmienda en develop)

La edición OSTF 5.4.0 incluye `01-song.ostfl.json`. Los lectores Lite deben aceptar esa nomenclatura anterior. También pueden abrir `song.ostf.json` si su contenido identifica una canción Lite compatible. En los tres casos se comprueban el identificador, la versión y la estructura de la canción.

Para adoptar la nueva extensión basta con renombrar el archivo Lite independiente. Se conservan los bytes, el SHA-256 y las reglas de expansión. Actualiza las referencias a su ruta. Al abrir un archivo existente se conserva su nombre hasta que el usuario pida renombrarlo o guardar una copia.

[D6-112](SPECIFICATION.md#lite-filename)

<a id="portable-dspの生出力を比較する条件"></a>
## Condiciones para comparar la productividad de DSP Portable

Para comparar renderizaciones tras migrar un grafo de la versión fijada 1.0.0 a la candidata 1.1.0, identifica el mismo grafo, estado inicial, flujo de entrada, frecuencia de muestreo, ancho de canal y solicitud de cola. Registra la salida en orden de fotogramas del reloj de procesamiento y colócala según la compensación declarada por cada grafo. Si hay un error numérico, registra los fotogramas terminados y la posición del fallo. Declara las primitivas y conexiones admitidas. Se heredan el orden de las operaciones, el reinicio, el ancho de señal y las reglas de coma flotante sin añadir un esquema de migración.[PORTABLE DSP estándar.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PORTABLE_DSP.md)

<a id="固定版の再現性記録を持ち越す場合"></a>
## Si se transporta el registro de reproducción de la versión fija

El objeto de la comparación realizada en Reproducibility 1.0.0 está el activo exacto y el selector especificado por la reclamación. Los valores de esperanza almacenados y las observaciones que se ejecutan añaden un ID diferente, manteniendo el entorno en comparación, los resultados y los objetivos. Cuando se incluye en la versión candidata como historial, se puede consultar las observaciones realizadas en la entrada original. La reivindicación de la nueva situación de la versión candidata requerirá una evaluación diferente de la situación.[Reglas de comparación y observación de la versión fija.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/REPRODUCIBILITY.md)

<a id="musical-expressionのsource-tickの継承"></a>
## La herencia de Source Tick de Musical Expression

Cuando el candidato expresa 1.1.0 trasciende la misma dimensión, unidad y rango de puntuación de la versión fija 1.0.0, obtendrá el mismo valor de rango desde el mismo Source Tick. El límite de destino incluye el ticket de inicio, excepto el ticket de final. El punto de final se utiliza en la línea delante de la mano, y si el punto final es antes del final, se mantiene su valor dentro de la gama. No hay valor fuera de los límites. La entrada de esta operación está vinculada a la puntuación de la línea y su definición de vocabulario, y no es necesario que se refiere al informe de almacenamiento del autor. La solución de la competencia y la pertenencia de los destinatarios se hará de acuerdo con el procedimiento diferente de Interpretation. Heredar el significado de los esquemas existentes, los trabajos de almacenamiento y los informes de interpretación.[Las reglas 3 a 9 de la norma fija](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/MUSICAL_EXPRESSION.md)

En la expresión candidato, se mantiene independiente de las propuestas calculadas y las expectativas guardadas por el autor. La interpretación, la contribución y las razones de la competencia que se utilizan para la propuesta de nota se pueden presentar en una versión fija del informe. Los anfitriones que almacenan los informes recién calculados se conectan a la expresión de puntuación en el momento de ejecutar, no escriben los informes almacenados del mismo ID y asignan un nuevo ID. Cuando se aplica a la nota, se verifica de nuevo la entrada actual, el alcance de protección y las condiciones obligatorias.[Interpretación de los informes y su herencia.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/MUSICAL_EXPRESSION.md)

<a id="implementation-profileの版と機能の照合"></a>
## Implementation Profile y su función.

Cuando la implementación combina un candidato de 6.0 con una versión fija, escribe la familia y la versión que funcionan efectivamente en cada reclamación de Implementation Profile 1.0.0. Para los huéspedes que despliegan un Lite fijo a Core 5.4.0 y luego se trasladan a una versión candidata con otra operación, la declaración de conversión de Lite se limitará a I/O de la versión fijo. El destinatario se refiere a la dirección de conversión, límites y fundamentos de la reclamación que se refiere a la misma oferta. Este tratamiento se puede utilizar de forma simultánea con los esquemas de versión fija y los archivos existentes.[Normas del heredero.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)

El anfitrión en una oferta, cada requisito de la versión contractual de módulo, operaciones, serie de documentos, versión de documentos, funciones, límites superiores y relaciones de dependencia. El contrato de conversión completo de la Lite fija incluye tanto las direcciones de extinción como de reducción. Si no se puede determinar las limitaciones de una reclamación limitada o si no se puede interpretar el significado de la función con espacio nominal, se trata de una falta de solución. El SDK de referencia evalúa por orden de la declaración y devolve primero el ID de la oferta y el curso de evaluación que cumple todas las condiciones. Esta es una prioridad en la implementación de referencias, y los anfitriones pueden expresar y evaluar las ofertas individuales.

<a id="現在検証できるostfpの経路"></a>
## Ahora se puede comprobar la ruta de OSTFP.

5.4 Cuando se extrae un snapshot de música de los padres, el SDK de referencia identifica los documentos de generación y reproductividad y los mensajes de intercambio, excepto los activos que son exclusivos. Si ambos documentos musicales y el historial se refieren a la misma ID de activo, la banda de los documentos musicales se vincula y deja un bit completo de activo. Las entradas pasadas registradas en las demandas de producción se mantienen a los padres. El nuevo identificador de snapshots se calcula en relación con el bit completo de ZIP obtenido. Si no se puede determinar la dependencia de documentos y expansión fuera de la respuesta, esta proyección se reserva.[Normas del paquete heredero.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md#42-musical-snapshot)

Al comienzar la edición de la versión fija, el anfitrión puede identificar a todos los miembros de la canción de snapshots preparados. El SDK de referencia es la misma regla que la creación de contexto de la generación para comprobar la pertenencia de los documentos musicales y de los activos correspondientes. Si el catálogo recibido contiene un documento de generación o reproducción o un mensaje de intercambio, rehaque el catálogo. `musical-snapshot` Y si lo dicen, el examen fallará.[Versión de música de snapshots.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md#42-musical-snapshot)

La versión fija de los proyectos se puede transferir a Eficient Exchange 1.0.0. `full-project` Manifest 1.4.0 y todos los miembros pueden ser entregados. Mantiene cada rango de bytes de Score, Expression, DSP, Asset, historial de producción, registros de reproducción y cualquier documento desconocido, y coincide con el Manifest real y los valores de visualización en el catálogo. Si hay una declaración de activos externos, no se puede crear un catálogo cerrado. El SDK de referencia conservará la interpretación de la dependencia de los documentos no conocidos obligatorios. La transacción editada confirmó su dependencia musical, excepto su historia. `musical-snapshot` Se necesitará. Los registros de producción que se refieren al ZIP original continúan utilizando el identificador de todo el ZIP.[3o y 4o de la norma fija.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EFFICIENT_EXCHANGE.md)

| Objetivo | Entrada y salida. | Condiciones y resultados. |
|---|---|---|
| Traslado al proyecto. | Manifest 1.4.0 / Score 5.4.0 → 2.0.0-draft.1 / 6.0.0-draft.1 | Actualizar los documentos correspondientes y la vinculación y almacenar el 5.4 ZIP original en su historial. En caso de documentos no conocidos, se reserva la transferencia. |
| Traslado al candidato. |El resultado 6.0.0| Reincorporar los documentos activos. Los activos existentes se mantienen. Para las condiciones adicionales se debe consultar el proyecto de contrato de transición. |
| La actual edición se proyecta a 5.4. |El resultado 5.4.0| Convertir los documentos dependientes que corresponden con el actual score. No se incluyen los datos de la historia que se presentan en el resultado. |
| Recuperar la transición. | Proyecto o candidato OSTFP → antiguo ZIP en el historial | Se unen los transmisores declarados de 5.4 a una cima independiente y devuelven el bit completo del ZIP anterior. |

Por ejemplo, si un candidato cambia el nombre de la canción, la proyección 5.4 incluye el nombre de la canción después de la edición y la recuperación del historial vuelve al nombre de la canción antes de la transición. El único OSTF. [Condiciones de proyección de un solo core](NATIVE_MIGRATION_DRAFT.md#単体coreの54への逆投影) Ver el .

Utilice el ejemplo de DSP portátil fija 04 para comparar estos resultados [Ejecutar el muestreo](../../../../../examples/sdk/candidate_migration_roundtrip.mjs) Están preparados para ello. Después de la construcción de SDK, se ejecuta en la ruta del repositorio.

```text
node examples/sdk/candidate_migration_roundtrip.mjs reference/ostf-5.4.0/examples/04-portable-dsp.ostfp
```

<a id="1-互換性を分けて扱う"></a>
## 1o “Compatibilidad” y “compatibilidad”.

| Tipos | Significado | Lo que no se trata como lo mismo. |
|---|---|---|
| Reconocimiento | Se puede identificar el tipo de versión. | Comprender y editar todo el contenido. |
| Leer en | Se puede interpretar correctamente el significado de la declaración. | Reproducción de sonido, síntesis de canciones, edición de todas las funciones |
| Mantener | No se pueden perder datos o información desconocida. | Para entender la información nativa. |
| Conversión | Transmite la expresión entre el formato de partida y el formato de llegada exacto. | Siempre sin pérdida. |
| Reproducción y tratamiento | Utilizar un motor de dependencia real para obtener resultados. | Se unen con el motor. |
| El viaje | Exponer el rango especificado y expresar la naturaleza cuando se devuelve | Todos los trabajos, significados, apariencias y sonidos coinciden. |

El alcance que se puede declarar en el primer SDK se limitará a las operaciones e objetos implementados. Este starter no anuncia la realización de SDK que descarga todas las versiones antiguas.

<a id="2-基準となる既存の-family-組み合わせ"></a>
## 2.- Un conjunto de familias existentes.

A continuación se muestra el 5.4. `PACKAGE_AND_MIGRATION.md` Una combinación que heredará. No es posible añadir una nueva combinación de 6.0.

| Score | Producción | Distribuido | Música Nativa Generativa |
|---|---|---|---|
| 4.3.0 | 0.2.0 | `OSTF-Distributed-Session-0.2` / 0.2 | No hay |
| 5.0.0 | 0.3.0 | `OSTF-Distributed-Session-0.3` / 0.3 | No hay |
| 5.1.0 | 0.4.0 | `OSTF-Distributed-Session-0.4` / 0.4 | No hay |
| 5.2.0 | 0.5.0 | `OSTF-Distributed-Session-0.5` / 0.5 | No hay |
| 5.3.0 | 0.6.0 | `OSTF-Distributed-Session-0.6` / 0.6 | 1.0.0 |
| 5.4.0 | 0.7.0 | `OSTF-Distributed-Session-0.7` / 0.7 | 1.1.0 |

Manifest 1.4 mantiene las combinaciones que se muestran en esta tabla. Companion es arbitrario y no tiene que crear todo. Los nuevos documentos originales de Expression, DSP y Reproducibility están limitados a la combinación de 5.4. Que el antiguo perfil sea un nombre similar no es una razón para combinarlo con cualquier núcleo.

En el caso de que se añade la respuesta 4.0, 4.1 y 4.2, se**Versión exacta.**Resolver las reglas de entrada y conversión. No se declara que solo hay un esquema de 4.3 que responde a todo el 4.x. Si usa manuales antiguos o archivos de entradas dentro de los estándares ZIP, registra las versiones y fuentes que realmente se han adoptado.

<a id="54の各系列を60候補と併用する場合"></a>
### 5.4 Si se combinan las series con los candidatos 6.0

La propuesta de Fixed Efficient Exchange 1.0.0 se vincula a la lista anterior después de la modificación de las capas de música 5.4 fiestas completas del mismo proyecto. Las autorizaciones y protección de cada documento se resolverán por JSON Pointer y el activo requiere una declaración de modificación individual. En el caso de que el reciente tenga el mismo catálogo de SHA-256 bytes. Si la receta es vacía, se puede reconstruir con un traslado completo de activos. Cuando se utiliza esta ruta de un proyecto candidato, ver primero el rango que puede expresarse en la proyección a 5.4 fijo. La base es la distribución constante. `docs/EFFICIENT_EXCHANGE.md` y `docs/SDK_CONTRACT.md` §3。[El ejemplo de la propuesta.](../../../../../examples/sdk/score-proposal-intent.json)

de Efficient Exchange 1.0.0 `blobRequest` y `blobChunk` No depende de la versión OSTF del archivo que se entrega. El destinatario requiere una zona de semicondutura para el SHA-256 bits de un activo completo. El anfitrión verifica y soluciona el rango compartido con el cliente, y SDK sólo responde a la zona de solicitud después de que se cumpla con la identificación de los trabajos completos permitidos. Para el activo vacío, se utilizan los offset 0 y la longitud 0. Las respuestas incluyen la identificación completa de los activos, las zonas, las zonas reales de SHA-256 y las expresiones de Base64, y las referencias a los mensajes de solicitud. Basado en una versión fija. `SDK_CONTRACT.md` § 3 .`EFFICIENT_EXCHANGE.md` §6。

Expresión 1.1.0 de los candidatos es un informe de interpretación de la versión fija y `evidenceResourceIds` que se traslada.`implementation-report` El emisor vincula la interpretación e evidencia que se ha realizado con la entrada original. Aun después de pasar a otro puntuación, se mantiene el original para que se pueda ver el informe antiguo. Para registrar los resultados de ejecución sobre las nuevas entradas, ejecutar la interpretación en las entradas.

Portable DSP 1.1.0 en el candidato, la versión fija de la fuente de sonido alternativa `relationship`（`unassessed` O el `approximation`y `basis`（`author-declaration` O el `authored-fixture`Puedes registrarlo. Estos representan la conexión por parte del autor, y las regiones que reproducen siguen la elección de Production. Las comparaciones sonoras experimentadas se registran en el documento Reproducibility. Las declaraciones que no entran en la conversión limitada de SDK también pueden almacenar el original con la API de recibo de documentos similares.

La versión izquierda representa la versión de serie de los distribuidores fijos 5.4.0. La “versión fija” de la casilla de solicitud indica que se utiliza su versión como un protocolo de entrada o intercambio independiente. La definición integrada muestra la versión de la definición, y la versión del documento obtenido por el procesamiento en la columna derecha en el compañero. El alcance de cada operación. [Título de SDK](../../../../../sdk/SCOPE.json)El nombre de archivo del candidato. [Compatibilidad y gestión de la versión.](CONFORMANCE_AND_VERSIONING.md) Ver el .

| La serie clave | Versión 5.4 | La versión utilizada por los candidatos. | Conservación y intercambio. |
|---|---|---|---|
| `core` | 5.4.0 | 6.0.0 | Trasladar el puntuación y mantener una posición estable ID y tiempo. |
| `manifest` | 1.4.0 | 2.0.0 | Combinar las referencias de los documentos y los activos con el hash y almacenar el original en su historial. |
| `production` | 0.7.0 | 0.8.0 | Actualizar las referencias de puntuación de la sesión correspondiente. Se conservan las transiciones, incluidas las expansias que no se pueden procesar. |
| `distributed` | 0.7 | 0.8 | Los participantes, autorizados y comprometidos se mantendrán en el evento de la frase. También se puede elegir el formato ligero 0.1.0 para el estado preparado. |
| `plugin-context` | 1.4.0 | Versión Física | Se trata de un plugin independiente contexto. La edición se limita a las operaciones permitidas por el anfitrión. |
| `common` | 1.0.0 | 1.0.0 | Heredamos las definiciones comunes que los otros esquemas se refieren. |
| `musical-model` | 1.0.0 | 1.0.0 | Heredará la relación de propiedad entre la definición del modelo musical dentro de Score y la nota. |
| `notation` | 1.0.0 | 1.0.0 | Heredará información de recopilación y referencias a los artículos musicales en Score. |
| `interchange` | 1.0.0 | 1.0.0 | Heredará la vinculación de los informes I/O y los activos originales almacenados. |
| `audio-model` | 1.0.0 | 1.0.0 | Incorporado en la producción, aplicar el plan de edición del candidato y las restricciones adicionales de STFT. |
| `special-tracks` | 1.0.0 | 1.0.0 | La canción, la canción y el coro se conectan con los propietarios legales. |
| `generative-music` | 1.1.0 | 1.2.0 | Describe el nuevo contexto 6.0, solicitudes, candidatos y contratación. También se puede elegir el Package Evidence 0.1.0. |
| `generation-exchange` | 1.1.0 | Versión Física | Tratar las solicitudes, candidatos y resultados en el formato de intercambio original y guardar los ingresos de ZIP recibidos. |
| `musical-expression` | 1.0.0 | 1.1.0 | Actualizar las referencias de producción relacionadas con el documento de expresión correspondiente. |
| `portable-dsp` | 1.0.0 | 1.1.0 | Actualizar las referencias de los gráficos correspondientes y mantener la vinculación de los recursos y activos declarados. |
| `reproducibility` | 1.0.0 | 1.1.0 | Recuerda los recursos, las reivindicaciones y las observaciones de los nuevos objetos 6.0. También se puede elegir el Package Evidence 0.1.0. |
| `implementation-profile` | 1.0.0 | Versión Física | La declaración de habilidad, la versión objeto y la prueba se interpretan en el documento original. |
| `lite` | 1.0.0 | Versión Física | Se despliega a Core 5.4.0 y luego se despliega. La dirección inversa aplica la proyección a un coro fijo y la conversión de Lite estricta en orden. |
| `efficient-exchange` | 1.0.0 | Versión Física | Mantener las reglas de fragmentos, propuestas, orígenes de las transacciones y las sesiones. |

Por ejemplo, la regularización de Lite puede cambiar el vacío de JSON. Si es necesario la identidad original, se conservará el bit de entrada. En caso de que el contenido de la canción se encuentre en el viaje, reemplazar el Lite devuelto para comparar el contenido de Fixed Core. La versión fija. `examples/01-song.ostfl.json` El texto contiene letras y notas de hora en japonés.[La versión fija y el desarrollo.](../../baseline/README.md)

<a id="独立して交換する固定版文書の識別"></a>
### Identificación de documentos fijos que se intercambian independientemente

Para los siguientes documentos que se combinan con el candidato 6.0, se aplicará el texto estándar de la distribución 5.4.0, el original del esquema y las versiones de cada documento. El reciente se asocia con el identificador y la versión de la ruta. No se puede determinar el nombre de archivo o la versión de los registros de host. El plan de implementación. [En el cuadro de los estándares 'fixedExchangeEntryPoints'](../../../../../registry/specification-plan.json) Y está. cada una de las `family` Responde a `baselineSchema.id` y `fragment` La conexión es la entrada del examen.

| Identificar campos y valores. | Edición y valor. | Un esquema fijo que se aplica. |
|---|---|---|
| `protocol = OSTF-Plugin-Context` | `protocolVersion = 1.4.0` | Plugin Contexto. Las versiones de referencia son 4.3.0, 5.0.0, 5.1.0, 5.2.0, 5.3.0 y 5.4.0. |
| `protocol = OSTF-Generation-Exchange` | `protocolVersion = 1.1.0` | El cambio de generación. Las solicitudes y las referencias de los candidatos se aplican a las condiciones de la versión fija de Generative Music. |
| `profile = OSTF-Implementation-Profile` | `profileVersion = 1.0.0` | Implementación del perfil. Las versiones objeto de que se trate Claim y Offer se declararán en el documento. |
| `format = OSTF-Lite` | `version = 1.0.0` | Raíz de Lite. Se expande a Core 5.4.0. |
| `format = OSTF-Lite-Conversion-Report` | `version = 1.0.0` | Un poco `#/$defs/ConversionReport`y Diferenciar el éxito, el rechazo, la creación de ejemplos y los resultados de la ejecución en el documento. |
| `protocol = OSTF-Efficient-Exchange` | `protocolVersion = 1.0.0` | Ruta de Eficiente Exchange. Verificar las operaciones y los pagos de cada mensaje. |
| `format = OSTF-Transfer-Inventory` | `version = 1.0.0` | Eficiente intercambio `#/$defs/Inventory`y El Manifest que se envía sigue las referencias de la versión fija. |

Plugin Contexto 1.4.0 `score.version` en `6.0.0` Los documentos escritos no se aceptan. Los que se encargan de la versión fija, proporcionan información de identificación de Score y su empleo que han realizado la proyección correspondiente. Para reclutar a los candidatos recibidos en la versión fija de Generation Exchange, es necesario que se ajuste al objeto y el estado de los estándares y que realice las operaciones de reclutamiento. En el proceso de verificación estructural de los documentos no se modifica la canción.

Si se trata de un control off-line, el ZIP está establecido. `schema/` Lea todos los archivos y los `$id` y se registra. La relación entre las referencias. `$id` Resolver los estándares. Los ejemplos fijos 08 y 13 son los catálogos para describir varios escenarios. El objeto del examen es `scenarios[].messages[]` Por ejemplo, en el caso de que se trate de un artículo de la 08a edición. `artifacts[]` La longitud de SHA-256 se evalúa con la definición correspondiente.

<a id="厳密なlite書き出しの拒否"></a>
### El rechazo a la escritura de un poco.

La columna de código oficial de Lite 1.0.0 selecciona la repetición más corta que se reproduce junto con la etiqueta y la posición sin código de toda la barra (versión fija). `docs/OSTF_LITE.md` Artículo 5, 9). 4 bares `["C","G",null,null]` Mantenga los cuatro elementos.`[null,"G",null,"G"]` y `[null,"G"]` Se puede reducir. Si la misma etiqueta aparece continuamente, se recupera un evento independiente en cada bar cuando se repite.

Después de reproyectar el core del candidato a un core fijo, la escritura estricta de Lite 1.0.0 se juzga por todo el resultado proyectado. El informe de conversión. `source` Se trata de la URI Hash Bite de este coro fijo. El origen y la identificación de los candidatos de la proyección Core se mantienen en el resultado de la proyección inversa. En el informe de rechazo. `status` El `rejected` y el`output` Descuidar de ellos.

Versión Física `docs/OSTF_LITE.md` Los apartados 9 a 10 `$defs/ConversionReport` clasificar las pérdidas. Si no se puede reducir varios tracks a una melodía `multiple-tracks` El `/tracks` y en el registro. Si no se puede reproducir el director de la secuencia de los documentos, frases, unidades y alineamientos de lyrics, en la posición de la secuencia correspondiente. `lyrics-structure` Recordar el registro. Por ejemplo, en el caso de las letras y otros documentos en japonés,`/lyrics/documents` y `/lyrics/phrases` Se informará de ambos. Compartirlos permite que el anfitrión vea la información que ha enviado para guardar.

Si hay un perfil de grabación en Score `/notation` en `notation-data` Recordar el registro. En el clip `midiEvents` Si es así, en su posición. `midi-expression` Recordar el registro. Por ejemplo, el cambio de control del pedal se pierde cuando solo se extrae la nota. Aunque se puede convertir las notas en sí, se rechaza la conversión estricta de los puntos que incluyen estos.

Si el OSTFP está escrito directamente en Lite, el informe de rechazo `source` Identifica todo el ZIP de entrada. Cuando el título del Manifesto y el nombre de la canción son diferentes, Lite solo puede mantener un nombre de la canción.`manifest.json` y `/title` El `unsupported-field` Se reportará como. En caso de pérdida, los miembros de la Score que han sido designados por Manifest se pierden cada uno. `documentPath` para establecerlo.

La versión fija. `examples/06-lite-loss-report.json` El documento que no puede ser grabado en la Lite, es el Manifest. `documents[].path` El `documentPath`Una línea de letras vacías que representa todo el documento. `pointer`Clasificación de pérdidas. `unsupported-companion` Y lo hará. Las mismas reglas se aplican a cualquier documento adicional. El SDK, seguido del diagnóstico tradicional de Manifest Score, incluye los documentos en el orden de la declaración de Manifest. Si el diagnóstico total supera el límite máximo de 64 casos, se reportará que hay una ignorancia. Este cambio se puede expresar en una versión fija de la información.

Si no se puede determinar si debe mantener el ID de proyecto de OSTFP fijo, mantener el ZIP de entrada,`manifest.json` y `/projectId` en `identity-change` Se informará. Esta identidad puede ser ignorada, a menos que el ID especificado y explicado coincida con los valores de Manifest. La información editada en los títulos, documentos de paquete, activos y puntuaciones se verifica independientemente.

<a id="3-最初に実装する移行前の経路"></a>
## El primer paso antes de la transición.

En primer lugar, concluye la ruta "Ladgar 5.4 como 5.4 y mantener el contenido no modificado". Lo que se puede convertir en una clase interna de SDK no se llama la transición completa del formato. Si no se ha editado, se mantiene la línea de byte del documento original y de los activos y generan nuevos hash y referencias sólo si se reescribe intencionalmente.

5.4 para tratar con un nuevo SDK `version:"6.0.0"` No hay necesidad de cambiar la letra. Compartir la versión de SDK y la versión de archivo almacenado.

<a id="4-54--60-の変換を定義する順序"></a>
## 5.4 → 6.0 para definir la conversión de orden

Las transferencias de prueba mencionadas anteriormente se aplican a la gama indicada de candidatos. Las reglas oficiales de conversión se especifican en el siguiente orden.

1. Mantener el paquete original y el identificador real.
2. El significado de los nuevos Core y Companion, la combinación de perfiles y las condiciones obligatorias.
3. Los propietarios sin cambios mantendrán su significado y darán una respuesta clara a los campos que se mueven, dividen y integran.
4. Actualizar la compatibilidad de ID, JSON Pointer, referencias musicales, tiempo y unidades, Notation y Audio.
5. Los hashes de Score/Production, los pines de Companion, los bindings de los documentos de los activos, los roles de Manifest y los hashes se ajustan a los resultados terminados.
6. Las solicitudes originales de producción, los candidatos, las declaraciones de capacidad y el historial de observación se tratan como una línea de trabajo exacta del pasado. No se sustituyen las solicitudes o los candidatos a un nuevo estado de estándar por los identificadores anteriores.
7. Crear un nuevo resultado total y un informe de conversión como otro resultado. No eliminamos el proyecto original en conflicto de conservación.

Las versiones sencillas de la corteza de letras no cumplen entre 3 y 6. Si la estructura de Schema es similar, se registra el significado y la dependencia antes de que se decida que la conversión no es necesaria.

<a id="5-後方書き出しの判断表"></a>
## 5o.- El texto de la escritura posterior.

<a id="60候補ostfpから54への投影"></a>
### Proyección de 6.0 candidatos de OSTFP a 5.4

La presentación es Manifest. `1.4.0` y el score `5.4.0` Es una combinación. Si el candidato pasa el examen de entrada, saldrá en la medida en que cumpla las condiciones de la tabla. Si hay varias condiciones, hay que cumplir todas las cosas.

| Documentos y datos del candidato. | 5.4 La salida | Condiciones y devolución de información |
|---|---|---|
| Score | El escorregimiento actual. `5.4.0` Proyecto | Verificar las estructuras y referencias que se pueden expresar en 5.4 y actualizar el hash de puntuación de Manifest. |
| `productionSession` | Producción `0.7.0` | Actualiza el Score Pin. La extensión de host desconocida requiere una revisión separada. Los candidatos, incluidos los Render almacenados, verifican el historial de reedición común. |
| `expression`、`dsp` | Cada uno `1.0.0` | Actualizar el puntezo de puntuación y la producción necesaria en el rango de respuesta. Si no se puede confirmar la seguridad de la conexión, la expansión será cancelada. |
| `distributedSession` | Sesión distribuida. `0.7` | El número de participantes y el límite de reedición. La posición inicial del candidato se devuelve al resultado. El documento antiguo no contiene información sobre la ubicación y el reloj del candidato. |
| `generation`、`reproducibility` | Excepto los candidatos y los miembros de la lista. | Se requiere un límite de archivo claro. La evidencia en sí misma devuelve el antiguo empleo y el identificador. |
| arbitrario. `OSTF-Authored-DSP-Example` 1.0.0 y el activo | Mantener el trabajo original de los documentos y los activos que quedan. | Reexaminar la conexión y la conexión de la fuente. |
| Historia de la transición. | 5.4 Excepto de ZIP | Devolver el ID de la historia que no está incluido en la salida. La recuperación del ZIP de la historia se realiza por operaciones individuales. |

Condiciones y diagnósticos no resolvidos [Contrato de transición nativa.](NATIVE_MIGRATION_DRAFT.md#同梱文書の逆投影を阻む条件) Por favor vea.

<a id="audio-modelの移行レビュー"></a>
### Revisión de la transición del Audio Model

5.4 está en el esquema fijo, pero en la versión candidata se incorporan las ventanas STFT y los ID de activos de ventanas, y `ready` Se rechaza la incorporación del plan y el ID no resuelto. En el momento de la transición, se mantiene el documento original Production y la OSTFP, y no se incluye en su combinación como estado válido del candidato hasta que se decida la elección de las ventanas o el tratamiento de los objetos no resueltos. La eliminación de un ID de activo, el tipo de ventana y el cambio en el estado del plan requieren la confirmación de la intención de trabajo original y la vinculación.

Si la ventana está diseñada para usar el activo,`window: "asset"` Declarar y combinar el vínculo del activo de factor y el trabajo completo. Si el proyecto no está resolvido, el candidato `state: "unresolved"` Se puede registrar un ID no resuelto. Cuando hay un Render guardado, también se verifican las condiciones de reedición y aplicación del plan después de la transición y de la vinculación. Los resultados de la ejecución de los planes estructuralmente aceptados se verifican por separado.

<a id="音楽情報ごとの互換性"></a>
### Compatibilidad de la información musical.

| Información | El tratamiento en la forma antigua. | Limitaciones para reportar |
|---|---|---|
| Notas existentes, código, MIDI, configuración | En la versión de los objetos se muestra el alcance de la expresión. | Si se desvanece la información y el juego. |
| Modelo y modelo musical. | Responde a la estructura real y la expresión del tiempo de la versión objeto. | La proyección en MIDI puede no conservar el registro completo. |
| Lyrics, Voces y Tracks Especiales | Seguir las reglas de conversión de la versión estándar para mantener el original de lyrics, voces, phoneme y voces. | Los resultados de la copia de lyrics son incompatibles, la falta de foneme y las características de la canción. |
| Plano de edición de Audio Model | Diferenciar el alcance que se puede entender en la versión objeto, el documento original que se mantiene, el sonido real. | Si se mantiene el sonido, puede perder la posibilidad de reeditar. |
| Expression | Se puede guardar el objetivo original y, si hay cambios concretos en el juego, se puede registrar. | El viejo lector no puede interpretar su intención. |
| DSP portátil | La versión objeto puede ser expresada utilizando un proceso alternativo y sonido real, o no puede ser escrito en su alcance. | En el mismo nombre, no se puede determinar la igualdad sonora. |
| Native Plugin estado | Mantener el identificador original y los datos de estado real. | Posibilidad de utilizar los plugins en el medio receptor. |
| Generación / Reproducibilidad | Conservar la relación exacta de las versiones y los resultados originales. | No se puede cambiar el antiguo protocolo en el mismo sentido. |
| Lite | Explicar cualquiera de las proyecciones con despliegue formal, cortes estrictos y pérdidas. | No apagar el sonido, la configuración de producción, múltiples track, etc. |
| Extensiones desconocidas | Mantener como datos originales almacenables y, si no se sabe el significado necesario, dejar de editar y convertir completamente. | No se trata de la desconocida. |

Si se utiliza un sonido alternativo, es necesario que el activo real, el alcance del objeto, la elección de reproducción y la inhibición del procesamiento original. No se trata de orden de renderización que aún no se ejecuta como un sonido terminado.

<a id="6-変換記録に必要な情報"></a>
## Información necesaria para el registro de conversión

En primer lugar, utilizar la estructura de informes real en Interchange / Lite. Si no hay elementos necesarios, se complementará con el Modificación 6.0 y no se puede nombrar el propio JSON como un perfil estándar.

En el caso de la transformación en el momento de desarrollo se proporcionan las siguientes informaciones:

| Objetos | Contenido |
|---|---|
| La dirección | Combinación exata de forma, versión y familia de salida y llegada |
| Rango de | Documento, track, rango de tiempo, ID, activo, operaciones objeto |
| Responder | Identificación de la ubicación original y la nueva ubicación. |
| Tratamiento | Mantener el significado, la proximidad, el mantenimiento del trabajo anterior, la pérdida o la falta de respuesta. |
| Activo | de los activos existentes y de la dependencia que todavía se necesita. |
| Historia | Archivo original, solicitud y identificación de los observadores y la relación de nuevos resultados. |
| ejecutar | Converter y versión, condiciones de ejecución |
| estado | Estado y evidencia: pendiente de implementación, implementado sin ejecutar o resultado observado al ejecutar |

Sólo agregando el archivo original no se llama la conversión nativa sin pérdida. JSON es el mismo valor y la línea de bytes es el mismo.

<a id="7-将来の具体的な受け入れ例"></a>
## 7.- Exemplos concretos de aceptación futura

A continuación se**El caso planificado.**Y no lo hacen en el Starter.

- 5.4 Proyectos no editados para mantener datos, documentos antiguos y activos desconocidos.
- En caso de ausencia de las condiciones necesarias conocidas, no devuelve el valor de éxito vacío y muestra el objeto de falta.
- Para las entradas que han cambiado la expresión con el mismo resultado, no se adopta el candidato de producción antiguo como nuevo estado.
- Al editar una nota, actualice la pin correspondiente y no cambia de forma intencional otra pista, letras, sonido o historia.
- Cuando se expone a la versión anterior que no responde al procesamiento dedicado portátil, sin una alternativa real no logrará escribir un procesamiento de voz fiel.
- 4.x para la proyección de lyrics y vocal coral, mantendrá la relación con el ID original y informará de los elementos que no pueden ser expresados.
- Si el vacío de JSON o la compresión de ZIP solo cambian, se diferencian los cambios en el bit de los resultados y los cambios en el estado musical.

El informe de implementación futura muestra el caso elegido y los resultados reales. Las expectativas que hay aquí no se muestran en los registros.

<a id="8-関連資料"></a>
## 8 - Documentos relacionados

<a id="m5設計判断案の根拠"></a>
### M5 La base del proyecto de resolución

Identificadores de prueba, miembros del historial, rutas activas del perfil y contratos de actualización de pin [Contrato de transición nativa.](NATIVE_MIGRATION_DRAFT.md) Ver la referencia.

- La prueba previa de transición verifica la estructura física del ZIP y registra los identificadores, los perfiles y las declaraciones de los antiguos archivos. Si se puede comprobar la combinación existente, se incluirá el examen de vinculación de los documentos y los activos. Las versiones fuera del soporte mantienen una declaración y no confirman los resultados de la verificación de significado o de la transición.
- Un solo core mantiene el identificador de JSON original. En el conocido 5.4.0, los metadatos y las referencias son revisados por orden y los activos reales que dependen se registran como no confirmados. Las declaraciones antiguas y los campos desconocidos se mantienen y no se cambian.

- En el caso fijo de Generation Exchange 1.1, la conexión entre el historial y el trabajo depende de los identificadores de byte de la demanda original JSON y de todo el OSTFP. El documento de transición, el activo y el estado se asignan nuevos identificadores, y los registros de la presentación original y los candidatos se refieren en el trabajo anterior. Para tratar los trabajos existentes como una presentación a la transición, se necesitará una nueva solicitud y solicitud.
- El manual de integración fijo de Generation Exchange §4 se describe como OSTFP 1.3 en el ZIP requerido. Por lo tanto, las normas 5.4 `PACKAGE_AND_MIGRATION.md` Los ejemplos fiables 10 y 12 utilizan Manifest 1.4.0 y Score 5.4.0. La prueba actual de SDK es la combinación de los últimos. El objeto de 1.3 mantiene la versión original como una versión distinta y no se puede cambiar a 1.4 en forma no verificada.
- Se recomienda que el ID de respuesta del polinización sea un ID de referencia en la Generación de cambio fija § 2. Las respuestas sin ID reportan la coincidencia de la solicitud de trabajo de Dajest Carsol con la petición que ha sido entregada por el llamador. El proceso de transferencia futura no debe complementarse con un ID de respuesta sin evidencia.

[ARCHITECTURE.md](ARCHITECTURE.md)、[DECISIONS.md](DECISIONS.md)Después de los estándares. [PACKAGE_AND_MIGRATION.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)、[SDK_CONTRACT.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md) Ver la referencia.
