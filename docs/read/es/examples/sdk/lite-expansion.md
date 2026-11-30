<a id="lite-100-展開例"></a>
# Expandir una canción Lite 1.0.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/lite-expansion.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/lite-expansion.md) [![Español](../../../../images/nav/lang-es.svg)](lite-expansion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/lite-expansion.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/lite-expansion.md)



En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

<a id="3拍子の2小節を試す"></a>
## Probar dos compases en 3/4

Abre el ejemplo o copia el JSON. Con el SDK de Python instalado, ejecuta los comandos en la raíz del repositorio. Usa nombres nuevos para el Core, el archivo Lite recuperado y el informe.

[practice.ostfl](../../../../../examples/sdk/practice.ostfl)

```text
ostf-lite expand examples/sdk/practice.ostfl practice.ostf --report expand-report.json
ostf-lite collapse practice.ostf restored.ostfl
```

`expandLite(value, 16)` O el `expand_lite(value, 16)` En el siguiente caso, el valor lógico de JSON.

```json
{"format":"OSTF-Lite","version":"1.0.0","title":"練習曲","meter":"3/4","sections":[{"name":"A","bars":2,"chords":["Am",null],"notes":[{"at":[1,3],"duration":0.25,"pitch":69}]}],"lyrics":""}
```

![Dos compases a 960 PPQ. La nota empieza a un tercio del primer pulso y dura un cuarto de pulso. Solo el primer compás tiene acorde.](../../../../images/workflows/es/practice-chart.svg)

Los dos compases duran 5760 ticks a 960 PPQ. Solo el primero contiene Am. La nota empieza en el tick 320, dura 240 ticks y no tiene velocidad especificada. La letra vacía se conserva como una frase. La expansión y el regreso a Lite con la CLI de Python y el SDK JavaScript dieron los mismos valores musicales.

expandLiteBytes y expand_lite_bytes conservan los bytes UTF-8 originales y devuelven el valor Core expandido. Una duración de 0.25000000000000001 o una clave JSON duplicada provoca un rechazo.

Guarda una copia de la salida de convertLiteToCore o convert_lite_to_core. La longitud y el SHA-256 identifican esos bytes exactos. Ambos SDK escriben texto japonés en UTF-8. El formato de los números puede variar entre serializadores.

Al volver a Lite, la pista de melodía se llama Melody y el tempo predeterminado se omite. Si se cambia el ID de una nota, la exportación estricta señala su ubicación porque expandir el Lite asignaría el ID original.

Usa convertCoreToLite o convert_core_to_lite con un Core independiente. El tempo 120.10 se puede escribir como 120.1. Si 120.10000000000000001 se redondearía a 120.1, la conversión se detiene.

Si solo se cambia el ID de la nota, LiteCollapseError indica different-value en /tracks/0/clips/0/notes/0/id.

En un OSTFP con solo el score, el título del manifiesto debe coincidir con el del score y no debe haber documentos adicionales, recursos, enlaces, metadatos ni extensiones. Pasa el projectId a convertOstfpToLite o convert_ostfp_to_lite solo si se puede descartar la envoltura. La huella de origen cubre todo el archivo.

5.4 Exemplos oficiales `03-musical-expression.ostfp` En el caso de que se entregue a la misma API y se especifique un URI de I/O, se denega el informe. `losses` Entra el siguiente punto. El vacío `pointer` Se refiere a todo el documento de expresión.`04-portable-dsp.ostfp` Y entonces `production.json`、`dsp.json`Documentos complementarios. `example.json` Volvemos a esta orden. Tanto el transformador ZIP SHA-256 como el director de los trabajos pueden ser obtenidos desde el informe.

```json
{ "code": "unsupported-companion", "documentPath": "expression.json", "pointer": "", "severity": "not-representable", "description": "Strict Lite collapse: source-member." }
```

Converter de ambos idiomas puede detectar tres tipos de pérdidas como el ejemplo oficial de la versión fija. El siguiente comando es el código final 1 y devolve el informe JSON a la salida estándar, incluyendo las instrucciones de juego, los documentos de expresión y la ubicación del ID del proyecto.

```text
ostf-convert collapse-package-lite reference/ostf-5.4.0/examples/03-musical-expression.ostfp song.ostfl
```

En el paquete mínimo con un solo punteado, si el creador puede comprobar que el ID del proyecto es para los raperes abandonados, al final `--wrapper-project-id ID` que se designan. Cuando se realiza una conversión estricta, escribe Lite en un nuevo archivo y regresa la identificación de los códigos 0 y I/O.

Indica los URI de origen y salida para solicitar el informe, por ejemplo urn:example:lite-source y urn:example:core-output. El informe de una conversión completada incluye el SHA-256 y la longitud en bytes de cada archivo.

Si cambian los ID de la nota y del clip, issues registra un hallazgo different-value y la ubicación original de cada cambio.

Una conversión estricta con URI registra el ID de nota cambiado como identity-change con estado rejected. Identifica el archivo original por su SHA-256 y omite la entrada output.

Si el título del manifiesto difiere del score y el ID de la nota difiere del producido por la expansión, el informe ubica /title en manifest.json y el ID en el miembro del score.

Si la primera nota se prolonga más allá de la sección, la exportación estricta indica timing-not-representable en /tracks/0/clips/0/notes/0/duration.

Si solo se añade un subtítulo a Song, autoriza subtitle en projectCoreToLite o project_core_to_lite. El informe usa allow-loss y enumera /song/subtitle. El original conserva el subtítulo.

Omitir Song.languages conserva el idioma del documento de letra. La lista de pérdidas identifica el primero y el Lite conserva lyricLanguage.

Los casos compartidos comprueban la precisión numérica, Unicode, los límites de bytes y los informes de rechazo. Las cuatro pruebas específicas que cubren estos datos y la proyección del proyecto pasaron en cada SDK.

[Cortesía.json](../../../../../sdk/fixtures/lite-cases.json) · [Cortesía de los Casos.json](../../../../../sdk/fixtures/lite-collapse-cases.json)

Los cuatro acordes Am, F, C y G caben en Lite. El archivo Core del ensayo también contiene un subtítulo y una lista de idiomas de la canción. Si el músico permite omitir solo el subtítulo, el SDK se detiene en /song/languages. El informe identifica el Core original por URI, longitud y SHA-256, con política allow-loss, estado rejected y sin archivo de salida. Se puede seguir usando el original hasta decidir qué información omitir.

[Core](../../../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../../../examples/sdk/lite-projection/inspect.py)

El grupo necesita los cuatro acordes del proyecto. Abre el ejemplo y autoriza la omisión del subtítulo y la lista de idiomas. El SDK devuelve la secuencia en Lite e indica en qué parte del score estaban ambos campos. La huella de origen identifica el proyecto entero. Si contiene una grabación o un documento de producción, conserva el proyecto y consulta el informe de rechazo.

[rehearsal.ostfp](../../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [JavaScript](../../../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../../../examples/sdk/lite-projection/project.py)

En un editor JavaScript, el músico puede abrir otra canción durante una conversión a Lite. El informe conserva los URI de entrada y salida del inicio de la exportación, aunque el host los proporcione mediante getters. La huella de origen indica a qué canción corresponde la secuencia resultante.
