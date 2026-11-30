<a id="ostfp曲名編集の参照更新例"></a>
# Actualizar las referencias al editar un título en OSTFP

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-title-rebinding.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/ostfp-title-rebinding.md) [![Español](../../../../images/nav/lang-es.svg)](ostfp-title-rebinding.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/ostfp-title-rebinding.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/ostfp-title-rebinding.md)



El Manifest se encuentra listado por Portable DSP 1.0, Expresión 1.0 y Production 0.7 y supone el paquete en que los dos primeros se refieren a Production. Las referencias de puntuación para cada documento coinciden con la SHA-256 de puntuación previa a la edición.

1. El antiguo paquete. `previewOstfpScoreTitleEdit` O el `preview_ostfp_score_title_edit` En el caso de los cambios, se procederá a la verificación de los objetos y los objetos. Si el objeto de confirmación es vacío, SHA-256 se encuentra en resultingSha256 (en Python resulting_sha256) después de actualizar cada referencia. Las referencias que indican el mismo objeto reportan SHA-256 después de la misma actualización. Verificar también el número de bajos de salida de ZIP32 sin compresión y la bandera superior. Por ejemplo, si las entradas están comprimidas y sólo la salida sin compresión supera el límite superior del archivo establecido, la previsión informará sobre el largo y el exceso de la salida, y el almacenamiento de los errores de restricción de recursos.
2. Identificar el antiguo paquete y un nuevo nombre. `replaceOstfpScoreTitle` O el `replace_ostfp_score_title` que lo entregan.
3. En la salida de todos los documentos. `/score/sha256` Se trata de un nuevo escorregimiento, expresión y DSP. `/productionSha256` La actualización de la producción. Los diagramas de documentos del Manifest se adaptan a la línea de bajas después de cada actualización. Se mantiene la línea de bajas de los activos locales.

Por ejemplo, si la Expresión contiene un informe existente, no se puede avanzar a la salida limitada para cambiar el nombre de la canción porque está en el objeto de confirmación de la previsión. Este ejemplo muestra los resultados esperados. La ejecución no se realiza.

<a id="独立coreで既存の副題を置換する例"></a>
## Substituir el subtitulo existente en un core independiente.

Es un archivo independiente de Core 5.4.0 que se encuentra en el original. `"subtitle": "春"` El `"subtitle": "初春"` Para cambiar, primero verifique los valores y los identificadores antes de cambiar en previewCoreSubtitleEdit o preview_core_subtitle_edit. Identificar el nombre original y un nuevo título. `replaceCoreSubtitle` O el `replace_core_subtitle` que lo entregan. La diferencia de salida esperada es sólo en los tokens de la línea de letras, y se mantiene el vacío y otros metadatos. En caso de que no haya un error en el original, no hay ningún error. Este ejemplo no se realiza.

En OSTFP se obtiene el identificador original del paquete de la misma entrada y se le identifica el identificador y el nuevo subtitulo. `replaceOstfpScoreSubtitle` O el `replace_ostfp_score_subtitle` que lo entregan. En los documentos de paquete dentro de la gama de respuesta, se aplicará la actualización de dijeto que es la misma que el paso 3. Antes de guardar previewOstfpScoreSubtitleEdit o preview_ostfp_score_subtitle_edit, antes de cambiar el subtitulo, se puede comprobar la capacidad de salida de ZIP32 en referencia afectada, objeto de verificación y, si es necesario. Este ejemplo no se realiza.

La canción de Independent Core. `{"title":"季節"}` En caso de que se haya dado una línea de letras vacías a la API, se espera que `{"title":"季節","subtitle":""}` Se hará. Cuando se llama a la API de eliminación con este identificador de salida, la salida esperada será la misma que la canción original. Esto es un ejemplo de los resultados esperados, y la ejecución no se ha realizado.

La previsión que añade los subtitulos de una columna de letras vacías informará antes de agregar null (None en Python) y después de agregar como columna de letras vacías. La previsión de eliminación informa sobre el contrario. Si desea guardar la adición o eliminación en OSTFP, utilice el identificador original del paquete para comprobar la actualización de referencias de los documentos de embalaje después de la salida y Manifest.

Antes de añadir un subtitulo de una línea de letras vacías en OSTFP, use previewOstfpScoreSubtitleAddition o preview_ostfp_score_subtitle_addition. Antes de eliminar, use previewOstfpScoreSubtitleRemoval o preview_ostfp_score_subtitle_removal. Ambos reportan los objetos de confirmación que necesitan almacenamiento y, en caso de falta de objetos de confirmación, no reportan la longitud de salida de ZIP32 sin compresión y el límite superior. Este ejemplo no se realiza.
