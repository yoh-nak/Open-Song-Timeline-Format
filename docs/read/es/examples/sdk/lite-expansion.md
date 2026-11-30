<a id="lite-100-展開例"></a>
# Expandir una canción Lite 1.0.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/lite-expansion.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/lite-expansion.md) [![Español](../../../../images/nav/lang-es.svg)](lite-expansion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/lite-expansion.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/lite-expansion.md)



`expandLite(value, 16)` O el `expand_lite(value, 16)` En el siguiente caso, el valor lógico de JSON.

```json
{"format":"OSTF-Lite","version":"1.0.0","title":"練習曲","meter":"3/4","sections":[{"name":"A","bars":2,"chords":["Am",null],"notes":[{"at":[1,3],"duration":0.25,"pitch":69}]}],"lyrics":""}
```

La potencia de salida esperada es PPQ 960, total 5760 Tick, código sólo para el bar del primer punto. `lite.chord.1.1` Tiene Core 5.4.0. Las notas de 320 Tick a 240 Tick en el clip, y la velocity se pierde. Las letras de la letra vacía también se mantienen como una frase de la letra. Este ejemplo no se realiza.

El archivo original de UTF-8 llama expandLiteBytes o expand_lite_bytes. El original de los resultados mantiene la línea de bajas que se ha descargado y el núcleo tiene un valor lógico desarrollado. Se rechaza la entrada que sustituya la duración de la nota por 0.2500000000001 o la entrada que describe dos veces la misma clave JSON. Este ejemplo tampoco se aplicó.

Para guardar como un archivo de núcleo, use convertLiteToCore o convert_lite_to_core. Almacenar una copia de la salida devuelta y adaptar la copia de los identificadores de salida y SHA-256. El lenguaje japonés se extiende como UTF-8 en ambos SDKs. Puede haber diferencias, como las cifras de índice, por lo que el identificador se obtiene de la línea de bajos que realmente se ha emitido. Este ejemplo no se realiza.

Si se transmite el valor lógico core de este ejemplo de implementación a collapseToLite o collapse_to_lite, se descuida el ritmo estándar y se espera que Melody incluya en melodyName debido a la pista melodía. Por ejemplo, si usted ha cambiado el ID de nota de Core, se rechaza porque no puede obtener el mismo ID en la reinstalación. Este ejemplo no se realiza.

Para convertir de nuevo a partir de un archivo Core independiente, use convertCoreToLite o convert_core_to_lite. Si el nombre de BPM es 120,10 se puede introducir en Lite como 120.1 del mismo valor decimal. Por ejemplo, si 120 100 000 000 0001 se vuelve 120.1 en el tipo de SDK, no se devolverá la salida de Lite. Este ejemplo no se realiza.

En el caso de que se cambie solo el ID de nota de Core, la razón de LiteCollapseError será diferente-value y el pointer será /tracks/0/clips/0/notes/0/id. Este ejemplo tampoco se aplicó.

Si se ha almacenado el mismo core en un OSTFP mínimo, asegúrese de que el nombre de la canción de Manifest coincide con el Score y no hay documentos, activos, metadatos y extensiones. Si el projectId es conocido como un raper, puede transferir su valor a convertOstfpToLite o a convert_ostfp_to_lite. El identificador de convertidor corresponde a todo el archivo y no solo a los puntos. Este ejemplo no se realiza.

5.4 Exemplos oficiales `03-musical-expression.ostfp` En el caso de que se entregue a la misma API y se especifique un URI de I/O, se denega el informe. `losses` Entra el siguiente punto. El vacío `pointer` Se refiere a todo el documento de expresión.`04-portable-dsp.ostfp` Y entonces `production.json`、`dsp.json`Documentos complementarios. `example.json` Volvemos a esta orden. Tanto el transformador ZIP SHA-256 como el director de los trabajos pueden ser obtenidos desde el informe.

```json
{ "code": "unsupported-companion", "documentPath": "expression.json", "pointer": "", "severity": "not-representable", "description": "Strict Lite collapse: source-member." }
```

Converter de ambos idiomas puede detectar tres tipos de pérdidas como el ejemplo oficial de la versión fija. El siguiente comando es el código final 1 y devolve el informe JSON a la salida estándar, incluyendo las instrucciones de juego, los documentos de expresión y la ubicación del ID del proyecto.

```text
ostf-convert collapse-package-lite reference/ostf-5.4.0/examples/03-musical-expression.ostfp song.ostfl.json
```

En el paquete mínimo con un solo punteado, si el creador puede comprobar que el ID del proyecto es para los raperes abandonados, al final `--wrapper-project-id ID` que se designan. Cuando se realiza una conversión estricta, escribe Lite en un nuevo archivo y regresa la identificación de los códigos 0 y I/O.

Si se necesita un informe de conversión, por ejemplo, indicar urn:example:lite-source en la URI de entrada y urn:example:core-output en la URI de salida. En caso de éxito, report.source y report.output se adaptan a las líneas bajas originales de la salida y SHA-256 bajas de la salida. Este ejemplo no se realiza.

Si se modifica el note ID y el clip ID, la comparación después de la reinstalación incluye diferentes valores y la ubicación original. La comparación de la misma longitud en una secuencia puede verificar varias modificaciones independientemente. Este ejemplo no se realiza.

Si se detecta una incompatibilidad de la nota ID en una conversión estricta que especifica un URI de identificación de I/O, el informe del error se rejeita y se registra como un cambio de identidad. El archivo original contiene SHA-256 y los elementos de salida se descuidan. Este ejemplo no se realiza.

Si el nombre de la canción de Manifest es diferente de Score y el ID de nota de Score también es diferente del resultado de implementación estándar, el informe de rechazo incluye /title de manifest.json y la ubicación del ID de nota de los miembros de Score. Este ejemplo no se realiza.

Si solo se prolonga la longitud de la primera nota del Core hasta el final de la Sección, la conversión inversa se niega en referencia a /tracks/0/clips/0/notes/0/duration y el informe de conversión incluye timing-not-representable. Este ejemplo no se realiza.

Si añade sólo subtitulos a la canción de core independiente, el subtitulo se expresa como un objeto de descuento en ProjectCoreToLite o project_core_to_lite, la política del informe de éxito se convierte en allow-loss y /song/subtitle se incluye en los perdas. En el original devuelto, se queda un subtitulo. Este ejemplo no se realiza.

Si la canción tiene lenguas y el mismo documento de lyrics core también tiene lenguaje, cuando se expresa y se traduce las lenguas, sólo la primera se registra en la lista de pérdidas y la última permanece en la lyricLanguage de Lite. Este ejemplo no se realiza.

Los datos de desarrollo para comprobar la misma entrada en ambos SDK [Cortesía.json](../../../../../sdk/fixtures/lite-cases.json) Y está. Si la barra de letras JSON de entrada se simboliza con UTF-8 se puede mantener la etiqueta de índice y la etiqueta de números originales del candidato redondo. Los resultados esperados están listados y la ejecución no se realiza.

En Python CLI, ostf-lite expand song.lite.json song.ostf --report expand-report.json se extiende y se transforma estrictamente en ostf-lite collapse song.ostf restored.lite.json. El nombre de salida indica un nuevo archivo. Este ejemplo no se realiza.

El cambio y las expectativas de los informes. [Cortesía de los Casos.json](../../../../../sdk/fixtures/lite-collapse-cases.json) También lo escribió. En el caso de que la nota ID del core original sea cambiada, se reportará el identificador original y las razones de rechazo y no se devolverá el resultado de la salida. Los datos no se ejecutan.

Los cuatro acordes Am, F, C y G caben en Lite. El archivo Core del ensayo también contiene un subtítulo y una lista de idiomas de la canción. Si el músico permite omitir solo el subtítulo, el SDK se detiene en /song/languages. El informe identifica el Core original por URI, longitud y SHA-256, con política allow-loss, estado rejected y sin archivo de salida. Se puede seguir usando el original hasta decidir qué información omitir.

[Core](../../../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../../../examples/sdk/lite-projection/inspect.py)

El grupo necesita los cuatro acordes del proyecto. Abre el ejemplo y autoriza la omisión del subtítulo y la lista de idiomas. El SDK devuelve la secuencia en Lite e indica en qué parte del score estaban ambos campos. La huella de origen identifica el proyecto entero. Si contiene una grabación o un documento de producción, conserva el proyecto y consulta el informe de rechazo.

[rehearsal.ostfp](../../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [JavaScript](../../../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../../../examples/sdk/lite-projection/project.py)

En un editor JavaScript, el músico puede abrir otra canción durante una conversión a Lite. El informe conserva los URI de entrada y salida del inicio de la exportación, aunque el host los proporcione mediante getters. La huella de origen indica a qué canción corresponde la secuencia resultante.
