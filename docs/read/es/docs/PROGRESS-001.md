<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-001.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-001.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-001.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-001.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 1–100

<a id="2026-11-27--m3のlite変換の数値検査とutf-8出力の統一"></a>
## 2026-11-27 — El control de los números de la conversión de M3 Lite y la unificación de la salida de UTF-8

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§1, 3, 5 y 9, también se aplicó la conversión inversa y la unión de valores decimales común en el desarrollo de bajas de Lite. El BPM rechaza las entradas que se pierden en torno a la precisión. La salida de Python se mantiene en el idioma japonés, etc. en UTF-8 y determina el límite de bits por la cantidad de simbolización real.
- No se realizaron pruebas y pruebas de construcción. A continuación, se elaboran los datos de compatibilidad de las dos lenguas en términos de letras numéricas, Unicode y límite de salida. La entrega oficial no está completa.

<a id="2026-11-27--m3のsong言語一覧の損失許容変換"></a>
## 2026-11-27 — Convertir el permiso de pérdida en la lista de idiomas de M3 Song

- Basado en el esquema 5.4.0 de la canción central fija y el docs/OSTF_LITE.md §10, se añadió la lenguaje de la canción a la extensión exhaustiva de ambos SDK. El lenguaje del documento de lyrics se queda en el objeto de la redistribución, y se reportan las series perdidas en su ubicación original.
- Actualizamos el alcance de respuesta de SDK para la implementación. El modo de género con un ID estable, la información musical general y la conversión aceptable de la pérdida de OSTFP no se han implementado. No se realizaron pruebas y pruebas de construcción. A continuación, veremos las diferencias entre los límites de entrada y la línea directa de ambos SDK. La entrega oficial no está completa.

<a id="2026-11-27--m3のsongメタデータの損失許容lite変換"></a>
## 2026-11-27 — M3 Perdida de los datos de la metadato permitido en la conversión de Lite

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §10, se añadió una conversión independiente para core, que sólo descuida los subtitulos y las explicaciones especificados en ambos SDK. Se registran las pérdidas de cada elemento y los identificadores de I/O, y el resto se hace una comparación estricta de reemplazo.
- No se realizaron pruebas y pruebas de construcción. A continuación, revisar el rango de lanzamiento de la conversión Lite y los límites restantes, y ampliar la conversión admisible a pérdidas en el rango que puede incluir todas las pérdidas. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite逆変換候補の原本位置診断"></a>
## 2026-11-27 — Diagnóstico de la ubicación original del candidato de conversión de M3

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§9-10, ambos SDK se colocaron en la posición original en el momento de la renuncia de la firma de tiempo, la sección, el código y las notas, para responder a los códigos de pérdida correspondientes.
- No se realizaron pruebas y pruebas de construcción. A continuación, comenzaremos con la conversión admisible de pérdidas en la medida en que se pueden explicar las conversiones correspondientes y todas las pérdidas. La entrega oficial no está completa.

<a id="2026-11-27--m3のostfp文書別拒否理由の集約"></a>
## 2026-11-27 — M3 OSTFP Documento de Resolución de Razones de rechazo

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§9-10, las razones independientes de rechazo de Manifest y Score en ambos SDK se muestran en el mismo informe. Si el candidato de Lite ha fracasado en la prueba estructural generada, se devuelve como motivo de rechazo que indica la ruta de puntuación.
- No se realizaron pruebas y pruebas de construcción. A continuación, identificamos más detalladamente la posición original en el momento de la generación de los candidatos y organizamos las tareas restantes de la conversión estricta y la conversión explícita de perjuicio. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なlite逆変換拒否レポート"></a>
## 2026-11-27 — RELATÓRIO REFERENCIO REFERENCIO REFERENCIO REFERENCIO M3

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §10 y schema/ostf-lite-1.0.schema.json, ambos SDK registran en el informe la negativa estructural de Core y OSTFP. Mantener el identificador original y las razones observadas, y ignorar el registro de los resultados de la salida.
- El informe se limita a las razones estructurales que se pueden detectar. No se realizaron pruebas y pruebas de construcción. A continuación se trata de las razones de la independencia de Manifest y Score y el rechazo antes de la reimplantación. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite逆変換の複数拒否診断"></a>
## 2026-11-27 — Diagnóstico de rechazo múltiple de la conversión de M3 Lite

- Basado en los docs/OSTF_LITE.md de 5.4.0 fijo §§9-10, ambos SDK recogen varias razones de rechazo a partir de la comparación de reimplantación de Core y las condiciones independientes del Manifiesto de OSTFP. Mantener la primera razón y la posición convencional, devolver hasta 64 y más banderas.
- Si no se puede crear un candidato de conversión, se rechaza temprano. No se realizaron pruebas y pruebas de construcción. A continuación, la razón se resuelve con el código de pérdida establecido y se trata de un informe de rechazo, incluido el identificador original. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite変換成功レポート"></a>
## 2026-11-27 — M3 Lite Conversion Report de éxito

- De acuerdo con el informe de conversión de los docs/OSTF_LITE.md §10 de 5.4.0 fija y schema/ostf-lite-1.0.schema.json, se implementó un informe de éxito de conversión de bajos estricto en ambos SDK. Recuerda el URI especificado y el ID I/O real.
- No se realizaron pruebas y pruebas de construcción. La siguiente recoge las razones de rechazo de la independencia y refleja en el informe de rechazo. La entrega oficial no está completa.

<a id="2026-11-27--m3の最小ostfpからliteへの厳密な逆変換"></a>
## 2026-11-27 — Conversión mínima de M3 de OSTFP a Lite

- De acuerdo con los docs/OSTF_LITE.md §9 de 5.4.0 fija y schema/ostf-package-manifest-1.4.schema.json, se implementó una conversión estricta de OSTFP mínima en ambos SDK. Debido a que no hay un valor estándar en el necesario projectId, la parte de llamada coincide con el valor especificado por el rapper. Si hay un nombre de canciones Manifest diferente de los datos de paquete significativo o de escores, se rechaza.
- No se realizaron pruebas y pruebas de construcción. A continuación, se implementará un informe formal que utilizará el identificador de la fuente de conversión y salida real. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なlite逆変換の拒否診断"></a>
## 2026-11-27 — Diagnóstico de rechazo de la conversión de Lite estricta de M3

- Ver los docs/OSTF_LITE.md de fija 5.4.0 §§9-10 y, en caso de que la conversión inversa estricta de ambos SDK detectó una inconsistencia de estructura, se aseguró de que se devolvió el error con la razón y el Pointer JSON original. Mantener el código de error SDK existente.
- En la primera implementación que informó de desacuerdos, el informe oficial que cubrió todas las pérdidas no se implementó. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la conversión estricta de OSTFP en el ámbito sin documentos, activos y metadatos significativos. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なcoreからliteへのバイト逆変換"></a>
## 2026-11-27 — Conversión de bits de Core a Lite de M3 estricto

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§9-10, ambos SDK permitieron obtener una línea de bajas de core independiente, la salida de Lite, SHA-256 y el mayor de bajas de ambos lados. Se admite una etiqueta de diez cifras equivalentes y se niega a la entrada en que los números se vuelven girados durante la lectura.
- No se realizaron pruebas y pruebas de construcción. A continuación, estructurar las razones de rechazo de la conversión estricta y luego tratar el rapper de OSTFP. La entrega oficial no está completa.

<a id="2026-11-27--m3の厳密なcoreからliteへの論理値逆変換"></a>
## 2026-11-27 — Convertir el valor lógico del M3 de Core a Lite

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §9, el SDK establece una etiqueta de Lite estándar y compara las entradas con el Core reapartado. El ID de generación se limita a los casos en que coinciden, incluido el abandono y la orden de secuencia de los campos arbitrarios.
- No se realizaron pruebas y pruebas de construcción. A continuación, se añaden las entradas de core bits y los identificadores de resultados, y se procede a la estructuración de las razones de rechazo y el tratamiento de OSTFP. La entrega oficial no está completa.

<a id="2026-11-27--m3のliteからのcoreバイト出力"></a>
## 2026-11-27 — M3 de la salida de core bits de Lite

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§1·8·10, se añadió API de conversión que devuelve el origen Lite y la salida core en ambos SDK y el largo de SHA-256 real. Establecer un límite máximo para el número de entradas y salida y el número de eventos de desarrollo.
- Los informes de conversión oficial y de conversión reversa no se han implementado. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de una estricta conversión y reimplantación de valores lógicos de Core a Lite. La entrega oficial no está completa.

<a id="2026-11-27--m3のliteバイト入力と時刻字句の検査"></a>
## 2026-11-27 — M3 Introducción de bites pequeños y prueba de la letra horaria

- De acuerdo con los docs/OSTF_LITE.md de fija 5.4.0 §§3–5, schema/ostf-lite-1.0.schema.json, se distribuyó la entrada UTF-8 en ambos SDK y se añadió un API que mantiene la línea de bajas original. Se rechaza el número en el que el reloj se ve en el punto de efecto por la clave de repetición y el giro hacia los puntos de menor flujo.
- No se realizaron pruebas y pruebas de construcción. Se trata de un identificador de la salida de core bits y el resultado de la conversión. La entrega oficial no está completa.

<a id="2026-11-27--m3のlite論理値展開"></a>
## 2026-11-27 — El valor lógico de M3

- De acuerdo con los docs/OSTF_LITE.md de 5.4.0 fijos §§3–8 y schema/ostf-lite-1.0.schema.json, prueba los valores lógicos de Lite 1.0.0 en TypeScript y Python para generar líneas de tiempo, códigos, melodías y letras sin sincronización de Core 5.4.0. El número máximo de eventos generados.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la prueba de la clave duplicada y de las letras numéricas de la línea de bit original, el identificador de los resultados de la conversión y la reducción estricta. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp副題追加削除プレビュー"></a>
## 2026-11-27 — M2 OSTFP Subtítulo Adicionar y eliminar Preview

- De acuerdo con el esquema de core song de 5.4.0 y el docs/PACKAGE_AND_MIGRATION.md §2, se implementó una previsión de adición y eliminación de subtitulos de OSTFP en ambos SDKs. Compartir la lista de referencias existentes, los objetos confirmados y el cálculo de las capacidades SHA-256 y ZIP32 después de la actualización.
- No se realizaron pruebas y pruebas de construcción. Se dirigió hacia M3 siguiente, confirmó el apoyo orientado de los docs/OSTF_LITE.md de 5.4.0 fijo §§1–5 y el perfil de ejecución. A continuación, comienza el examen de entrada de Lite 1.0.0 y la implementación exacta del tiempo de valor estándar, bar, código y nota. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題プレビューとostfpでの追加削除"></a>
## 2026-11-27 — M2 Independent Core Subtitle Preview y Adicionar y eliminar en OSTFP

- De acuerdo con el esquema 5.4.0 de la canción de core fija y el docs/PACKAGE_AND_MIGRATION.md §2, se implementó una previsión de subtitulos de core independientes en ambos SDK. Diferencia entre la línea de letras vacías y la ausencia de elementos. También se implementan archivos adicionales y eliminados en OSTFP y utilizan el mismo proceso de actualización de dijeto que la edición limitada existente.
- No se realizaron pruebas y pruebas de construcción. A continuación, implementar la previsión de adición y eliminación de subtitulos en OSTFP. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題追加と削除"></a>
## 2026-11-27 — M2 Independent Core Subtítulo añadir y eliminar

- Ver la definición de la canción para schema/ostf-5.4.0.schema.json en 5.4.0 fijo y implementar la adición de subtitulos y la eliminación explícita en ambos SDK. Se alinea el original, se insertan los añadidos inmediatamente después del token de nombre de la canción y se eliminan los miembros de subtitulo y una cancha.
- No se han implementado las aplicaciones adicionales y eliminadas para la previsión y la OSTFP. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la adición y eliminación de la previsión de Core independiente. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp副題編集プレビュー"></a>
## 2026-11-27 — M2 OSTFP Subtítulo Editar Preview

- De acuerdo con el esquema 5.4.0 de la canción central fija y el docs/PACKAGE_AND_MIGRATION.md §2, se añadió una previsión de subtitulos OSTFP para ambos SDK. Se solicita la capacidad de salida SHA-256 y ZIP32 después de la actualización, con referencia y tratamiento común.
- Si el valor es igual, la lista del objeto y el objeto de confirmación es vacía. Si hay un objeto de confirmación en los documentos de embalaje, etc., se descuida el dijeto de referencia y la capacidad ZIP32 después de la actualización. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de las especificaciones de inserción y eliminación explícita en caso de que no exista un subtigo. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp副題置換"></a>
## 2026-11-27 — Substitución de OSTFP de M2

- Se ha visto el esquema de core song de 5.4.0 fijo y los docs/PACKAGE_AND_MIGRATION.md §2 y se ha añadido un API para reemplazar los subtitulos existentes dentro de OSTFP en ambos SDK. En el mismo proceso que la edición de la canción, actualizar las referencias a Production Express y DSP correspondientes y los dijetos de Manifest, manteniendo los activos locales y el vínculo.
- La versión de paquete y la adición y eliminación de subtitulos no se ha implementado. No se realizaron pruebas y pruebas de construcción. A continuación, implementamos la versión previa del paquete. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題編集プレビュー"></a>
## 2026-11-27 — M2 Independent Core Subtítulo Editar Preview

- De acuerdo con la definición de la canción en schema/ostf-5.4.0.schema.json de 5.4.0, ambos SDK devuelven los valores antes de la modificación de los subtitulos existentes, SHA-256 y los puntos de cambio. Preview y almacenamiento utilizan el mismo proceso de reemplazo. Si el cambio es igual, el punto es vacío.
- No se realizaron pruebas y pruebas de construcción. A continuación, se confirmará la dependencia de los documentos de embalaje de OSTFP y se establecerá el alcance de aplicación del tratamiento de reintegración para la sustitución de subtitulos. La entrega oficial no está completa.

<a id="2026-11-27--m2の独立core副題置換"></a>
## 2026-11-27 — Substitución del subtipo independiente Core de M2

- Ver la definición de la canción para schema/ostf-5.4.0.schema.json en fija 5.4.0 y la descripción del subtitulo para COMPLETE_MANUAL.md. Añadió a la API pública la operación de combinar los identificadores originales en TypeScript y Python y reemplazar sólo los tokens de la fila existentes de /song/subtitle. Si el valor es igual, devolverá el original.
- Adicionar, eliminar o aplicar a las entradas que no existen subtitulos no se ha implementado. No se realizaron pruebas y pruebas de construcción. A continuación, añade la previsión de la redacción subtitular. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp曲名編集でのzip32出力容量"></a>
## 2026-11-27 — Capacidad de salida ZIP32 en la edición de la canción OSTFP de M2

- Basado en la estructura de paquete de docs/PACKAGE_AND_MIGRATION.md de 5.4.0 fijo, guardó y compartió el cálculo de tamaño de ZIP32 sin compresión en ambos SDKs. Cuando no hay cambios y no hay objetos de confirmación, la previsión de la bandera de la longitud del bito previo y el límite superior. Los activos locales también están incluidos en el cálculo.
- No se realizaron pruebas y pruebas de construcción. A continuación, verifique la dependencia de documentos con el esquema 5.4.0 fijo y comience con la edición limitada de los datos de core metá fuera del nombre de la canción. La entrega oficial no está completa.

<a id="2026-11-27--m2のostfp曲名編集プレビューと出力の共通化"></a>
## 2026-11-27 — M2 OSTFP Edición del nombre de la canción Preview y la composición de la salida

- Compartir el procesamiento de actualización de documentos de acuerdo con los docs/PACKAGE_AND_MIGRATION.md §2 de 5.4.0 fija en ambos SDK y devolver SHA-256 después de cambiar cada referencia. Si hay una declaración de activos externos, incluir el Manifest en la prueba.
- En caso de que haya un objeto de confirmación, el valor trascendental se ignora. No se realizaron pruebas y pruebas de construcción. A continuación, trataremos el tamaño y las limitaciones de salida de ZIP32 en la previsión. La entrega oficial no está completa.

<a id="2026-11-27--m2のexpressionとportable-dspを含むostfp曲名再結合"></a>
## 2026-11-27 — Reunir el nombre de la canción de OSTFP, incluido M2 Express y Portable DSP

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §2、`docs/MUSICAL_EXPRESSION.md` §9、`docs/PORTABLE_DSP.md` También he visto los dos esquemas 1.0. Actualizar las referencias de puntuación con la salida limitada de ambos SDK y actualizar la cadena de dijetos de DSP de expresión que se refiere a la producción y los dijetos de documentos de Manifest.
- El historial, los informes de la expresión, los renderos alternativos de DSP, el modelo audio de la producción y la extensión están confirmados. No se realizaron pruebas y pruebas de construcción. A continuación, comparte el procesamiento de salida y envíe un dijeto después de cada cambio en la previsión. La entrega oficial no está completa.

<a id="2026-11-27--m2のproductionのみを持つostfp曲名再結合"></a>
## 2026-11-27 — M2 Production solo con OSTFP re-conectar la canción

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Se ha referido al § 2 y se ha añadido la fuente de edición de canciones que ha integrado el digesto de Score, Production y Manifest en ambos SDK. Mantener los activos locales y el vínculo.
- Modelo de audio. `scoreSha256` La expansión de host se ha extendido a causa de la necesidad de verificación separada y se ha añadido al objeto de verificación de la previsión. D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados.
- No se realizaron pruebas y pruebas de construcción. A continuación se trata de la extensión de aplicación de la reunificación de Express y Portable DSP. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2のローカル素材付きostfp曲名限定出力"></a>
## 2026-11-27 — M2 Local Asset con OSTFP Nombre de la canción de salida limitada

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` De conformidad con el §1 y 3 se permitió actualizar los nombres de la OSTFP y los diálogos de puntuación con un activo local en ambos SDK. Mantener la línea de pasajeros y el vínculo del activo, y mantener la gama de adaptación de las API dedicadas a tres miembros.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la reconciliación limitada de los paquetes que solo tienen Production. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2の最小ostfp曲名限定出力"></a>
## 2026-11-27 — M2 mínima OSTFP de la canción limitada de salida

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` De acuerdo con el § 1, los identificadores originales se unen en ambos SDK y devuelven el ZIP32 que ha actualizado el resultado de los 3 miembros de la OSTFP y el dijeto de Manifest. Los documentos originales, pasaportes originales y no modificados se conservan.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la salida de los paquetes con activos locales sin cambios y enlaces. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2のostfp曲名編集影響プレビュー"></a>
## 2026-11-27 — M2 OSTFP El nombre de la canción Editar Impacto Preview

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` De conformidad con el § 1 y 2 se reportan las referencias digestadas de los documentos nativos Manifest que afectan al cambio de puntuación en ambos SDK, junto con el pasillo de documento y JSON Pointer. Los datos informativos y no transparentes pueden ser confirmados.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. La próxima vez se tratará de la salida limitada de Score Manifest que se integra con el mínimo OSTFP. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2の独立core曲名編集プレビュー"></a>
## 2026-11-27 — M2 Independent Core Edición Preview

- Física 5.4.0 `song.title` Y en base a la política M2, ambos SDK añadió una previsión que informó de los identificadores antes de editar y los nombres de la canción y los cambios. Compartir la misma generación de bajas que la sustitución, y reincorporar el identificador original en la edición real.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de un estudio de referencia sobre los dijetos afectados por la modificación del OSTFP Score. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m2の独立core曲名限定編集"></a>
## 2026-11-27 — M2 Independent core nombre limitado Editar

- Esquema de 5.4.0 estándar. `song.title` Y de acuerdo con la política de edición limitada de M2, ambos SDK añadieron una edición de canciones que coincide con el original SHA-256 y el director de byte. Sólo sustituye las líneas de letras JSON correspondientes, manteniendo otros bajos y el original.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la previsión de edición y el identificador de resultados. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit-clip-choice依存診断"></a>
## 2026-11-27 — Diagnóstico de dependencia de visit clip choice M1

- Física 5.4.0 `dependencies` y `ref` Se comparte el test de Core Validator con las entradas de visado fijas de ambos SDK. Si hay contradicciones en la dependencia compartida de Clip Choice, devolverá la posición de entrada y reportará el seguimiento fijo con un candidato como inadecuado.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la relación original y el rango de cambios de la edición independiente del título core de M2. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のclip-choice素材音源識別情報依存"></a>
## 2026-11-27 — M1 Clip Choice Asset, fuente de sonido y información de identificación

- Física 5.4.0 Core `ref` Consulte las listas y los lugares de almacenamiento. En ambos SDKs, el independiente Core Validator muestra los demás tipos de ID de almacenamiento, como activos, configuraciones de fuente sonora, contribuyentes y créditos, biblioteca de frases, generación y historia.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizó la realización de pruebas, pruebas y ejemplos, la obtención y divulgación de los activos externos. A continuación, se trata de la solución de dependencia en la lista de visitas fiestas. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のclip-choiceハーモニー歌詞依存"></a>
## 2026-11-27 — M1 Clip Choice Harmonía Lyrics Dependencia

- Física 5.4.0 `ref`、`harmony`、`timeline`、`lyrics` He visto a la. En ambos SDK se resuelve la dependencia de código, escala, cambio de origen, texto, frases, unidades de alineación y voces con el ID de almacenamiento.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la dependencia de activos, configuraciones de fuentes sonoras y información de identificación. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のclip-choice依存参照validator診断"></a>
## 2026-11-27 — M1 Clipe Choice Dependencia de referencia Validator Diagnóstico

- Física 5.4.0 `dependencies`、`ref`、`clipChoices` Se trata de la herencia del Cor § 67. En ambos SDK, examinar las repeticiones de escopes de dependencia y referencias, y reportar las deficiencias y descuidados sobre el tipo de respuesta de actualidad en JSON Pointer. Las referencias no actuales se mantienen y se diferencian entre los tipos no actuales.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la solución de la dependencia de la armonía y lyrics. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-clip-choice-validator診断"></a>
## 2026-11-27 — M1 Core Clip Choice Validator de diagnóstico

- Física 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` Y heredó Cor § 67, § 77, Take/Comp § 4. En ambos SDK, se reportan las referencias de elección y candidato, la repetición, la competencia de propiedad con Take Group y la compartición no resuelta entre diferentes grupos en JSON Pointer.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, veremos las referencias de dependencia y el estado de tratamiento de Clip Choice. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore保存済みvisit上書きvalidator診断"></a>
## 2026-11-27 — M1 Core salvado Visita sobre Validator Diagnóstico

- Física 5.4.0 `takeVisitSelection51` Y heredado Take/Comp se ha visto el § 9.1. En ambos SDK independiente Core Validator, se verifica el Plan Limitado y Visit, la zona de fuente real, la repetición de los grupos de escritura y las referencias Comp. Utilice el mismo procesamiento que Production para mostrar los errores de referencia de Plan y Visit en cada campo de entrada.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la diagnóstico del candidato y la referencia de selección de Core Clip Choice. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compクロップ対応validator診断"></a>
## 2026-11-27 — Diagnóstico de M1 Audio Comp Clop Validator

- 5.4.0 heredado Take/Comp §8 conecta la conexión de crop existente al paquete Validator de ambos SDK. Las diferencias de la posición, el gen, el conjunto de fíos y las no expresiones de los fíos parciales se muestran en la posición de la Región de salida y se añaden los resultados de la conexión.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas, pruebas, ejecuciones y decodificación sonoras. A continuación, se trata de una diagnosis de validador independiente de la lista de visitas almacenada por Core. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-comp構成regionメタデータvalidator診断"></a>
## 2026-11-27 — M1 Audio Comp Configuración de Región MetaData Validator Diagnóstico

- Figura 5.4.0 de Producción 0.7 Region·audioSource y heredado Take/Comp se ha visto § 8. En ambos SDK, el candidato y el director general de la salida, los referencias de activos y las irregularidades en el alcance del marco de declaración se reportan con JSON Pointer de la Región o el campo de activos. Compartió Audio Visit y la prueba.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se han realizado pruebas, pruebas y descontos. A continuación, conectar el diagnóstico de crop con el paquete de genes a Validator. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compトランジションvalidator診断"></a>
## 2026-11-27 — M1 Audio Comp Transition Validator Diagnóstico

- 5.4.0 de producción 0.7 `takeTransition51` Y en base a la herencia Take/Comp § 8, ambos paquetes de SDK Validator permitió obtener la ventana de declaración, el rango de candidatos, la repetición de la salida y el diagnóstico de los alimentos de conservación. Compartir el examen de Audio Visit y reportar las primeras incompatibilidades en cada Comp.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de un diagnóstico detallado del Director General de la Región y de la gama del marco de activos. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと無音のvalidator診断"></a>
## 2026-11-27 — M1 Core MIDI Comp NoteLink y diagnóstico de Validator sin sonido

- Física 5.4.0 `takeNoteLink51` Y en base a Take/Comp §6 y §7, ambos SDK Core Validator informará con JSON Pointer de ambos extremos de enlace, duplicar los grupos, el colapso de la nota de salida y la intrusión de la puerta de salida a la inundación del sonido.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la ventana de transición de Audio Comp, la repetición de la salida y el diagnóstico de Validator de Fede Manager. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcomp実体化済み出力validator診断"></a>
## 2026-11-27 — M1 Comp Realización de la salida Validator Diagnóstico

- 5.4.0 heredado de la fija Take/Comp § 4 y § 6. En ambos SDK se reportan las fuentes sin salida, pertenencia y zona, la bandera de almacenamiento, el reutilización de los objetos gestionados y la repetición de MIDI Output Clip con JSON Pointer.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata del enlace de notas de Core MIDI Comp y la ausencia de sonido explícita. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcomp編集マップvalidator診断"></a>
## 2026-11-27 — M1 Comp Editing Map Validator Diagnóstico

- Física 5.4.0 `midiCompRegion51`Producción de 0.7 `audioCompRegion51` Y heredado Take/Comp se ha visto el § 5. Core y Production Validator de ambos SDK reportan las referencias entre el candidato y Take, fuera de la ruptura, repetición y rango de los mapas de edición, con JSON Pointer.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la diagnosis de la bandera en el momento de la ausencia, pertenencia y conservación de la fuente de salida realizada. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のtake-group区間validator診断"></a>
## 2026-11-27 — Diagnóstico de Validator entre las zonas del grupo Take M1

- De acuerdo con la herencia de 5.4.0 Fixed Take/Comp §3, §4, Core y Production Validator de ambos SDK reportan en JSON Pointer las repeticiones de grupo de los mismos propietarios, repeticiones candidatos de la misma Take, referencia y rango de pertenencia, repeticiones de activos no pertenecidos.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la división de zonas de los mapas de edición de Comp y el diagnóstico de las referencias de candidatos. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のsectionアンカーと親takeのvalidator診断"></a>
## 2026-11-27 — M1 Sección Ancar y Padre Take Validator Diagnóstico

- Basado en la herencia de 5.4.0 fijo Take/Comp §3·§4, ambos SDK Validator de Core y Production reportar la desintegración de la anchura Sección, la repetición de Take ID, la falta de referencia de los padres y la circulación con JSON Pointer. Compartir la revisión y el examen.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se analizará el diagnóstico entre el grupo y el candidato. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のlive選択と履歴のvalidator診断"></a>
## 2026-11-27 — La selección en vivo de M1 y el historial del diagnóstico Validator

- Física 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` Y heredado Take/Comp se ha visto el § 9.2·§12. Core y Production Validator de ambos SDK reportan diagnósticos en vivo, peso y orden histórico con JSON Pointer. Compartir la revisión y el examen.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la ancaria Sección y el diagnóstico de referencia Take. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio保存済みvisit上書きvalidator"></a>
## 2026-11-27 — M1 Production Audio salvado Visita en Validator

- Física 5.4.0 `takeVisitSelection51` Y heredado Take/Comp de acuerdo con el § 9.1, ambos paquetes de SDK Validator se almacenan para diagnosticar la repetición, error de referencia, elección de fuente infiable y no intersección de audio. La producción devuelve los pases de documentos y las posiciones de referencia, estableciendo un límite de trabajo estándar de 100.000.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la política en vivo y el diagnóstico de los acontecimientos de la historia. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio保存時選択validator"></a>
## 2026-11-27 — M1 Production Audio, selecciona Validator

- Figura 5.4.0 Production 0.7 y Hereditar Take/Comp §4-6 de la selección de diagnóstico de almacenamiento se obtuvo de los paquetes de SDK Validator. El pasaporte de documentos, JSON Pointer y el ID del objeto se devuelven y se mantienen los códigos de diagnóstico de las consultas tradicionales.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de una consulta de referencia escrita en Audio Visit. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-take-group-validator"></a>
## 2026-11-27 — M1 Core Take Group Validator

- 5.4.0 heredado Take/Comp §4 y §5 se añadió Validator limitado que corresponde a ambos SDK. Reembolsar el grupo Comp ID, la propiedad Track y el tiempo de selección con el código de diagnóstico y JSON Pointer, y compartir la lista de visitas limitadas y los exámenes.
- STATUS, D6-111, alcance de respuesta, API y ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, conectar el diagnóstico de selección de la hora de almacenamiento de Production Audio a Validator. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のtake-group識別子と保存時選択"></a>
## 2026-11-27 — M1 Take Group ID y el momento de la selección

- 5.4.0 heredado de fijo Take/Comp se ha visto § 4·§5. En ambos SDK se verifica la referencia Comp, sin importar la política de realización de Track, ID de grupo, propiedad de Track y almacenamiento. Además de la diagnóstico existente de audio, se inspecciona la falta de canales de propiedad del grupo y las violaciones de género.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. En Validator se trata del diagnóstico de Take Group. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のtake-group-live選択と選択履歴"></a>
## 2026-11-27 — M1 Take Group Live Selección y Historia de la selección

- Física 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` Y heredado Take/Comp se ha visto el § 9.2·§12. En ambos SDK, el candidato en vivo actual y el peso, la orden del historial se verifica y el ID eliminado del historial se mantiene. Comparte audio y visualizaciones en vivo.
- Si el peso total del candidato limitado supera el rango de números, la opción de audio en vivo regulará la proporción con el peso máximo. D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la coherencia entre el identificador de Take Group y la elección del tiempo de almacenamiento. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-take区間所有"></a>
## 2026-11-27 — M1 Production Audio Take Zona de Propiedad

- 5.4.0 de producción 0.7 `audioTake51`、`audioTakeGroup51` Y heredado Take/Comp se ha visto el §3·§4. En ambos SDK, verifica la repetición de los intervalo medio abierto entre el mismo candidato Take, el grupo del mismo canal, la región no asociada y el grupo.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la selección en vivo y las referencias actuales y pasadas del historial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compクロップのフェード包絡"></a>
## 2026-11-27 — M1 Audio Comp Crosp Fédere.

- Figura 5.4.0 Producción 0.7 Región de reglas y herencia Take/Comp se ha visto § 8. Los dos SDK reportan y diferencian si el feed original se mantiene en la potencia o no puede expresarse en el feed de la Región existente por haber cortado parte de la lámpara.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas, pruebas, ejecuciones y decodificación sonoras. A continuación se trata de la repetición entre las zonas de candidato en Audio Take y el rango de grupo en el canal. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のaudio-compクロップのゲインと端数フレーム"></a>
## 2026-11-27 — M1 Audio Comp Crop Genes y cuadros finales

- 5.4.0 Producción 0.7 Región `gainDb` Se trata de la herencia Take/Comp § 8. Ambos SDKs devuelven la coherencia de los genes de almacenamiento y el rango de marco ideal calculable en un elemento separado. Las puntuaciones se devuelven en un conjunto de líneas exactas y no se hacen actualizaciones de datos redondos o almacenados.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas, pruebas, ejecuciones y decodificación sonoras. El siguiente se trata de la conservación y la posibilidad de expresar el fide original. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-compクロップ照合"></a>
## 2026-11-27 — M1 Production Audio Comp.

- Basado en la Figura 5.4.0 Production 0.7 y Hereditar Take/Comp §8, ambos SDK se ajustan a la salida de la Región sin transición que responde a un candidato único. Fit es la posición de comienzo y la tasa, y Native es la posición de comienzo y la posición de final después de la consideración del tempo.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se han realizado pruebas, pruebas y descontos. A continuación, se trata de la revelación de genes y marcados finales. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-comp構成regionの素材範囲"></a>
## 2026-11-27 — M1 Production Audio Comp Configuración Rango de activos de la Región

- Figura 5.4.0 Production 0.7 Region AudioSource y Hereditar Take/Comp §8 de acuerdo con la SDK para examinar el rango de grupo de candidatos y total de salida, el sumo de los recipiente y el rango de marco de declaración. Compartió el examen de límite del marco de activos existente.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se han realizado pruebas, pruebas y descontos. Se trata de un examen de nivel y tasa de crop de Native/fit. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-comp線形出力フェード"></a>
## 2026-11-27 — M1 Production Audio Comp Feed de salida lineal

- Figura 5.4.0 Production 0.7 RegionFeed y herencia Take/Comp §8 de ambos SDK `regions` Reproducir las fuentes de salida y comprobar la unión de la ventana de declaración y el jefe Fed. No se cambian los valores de sonido y de almacenamiento.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la extensión de los activos descodificados y de los generales FED dentro de la Región. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-compトランジション窓"></a>
## 2026-11-27 — M1 Production Audio Comp ventana de transmisión

- 5.4.0 de producción 0.7 `takeTransition51` Se trata de la herencia Take/Comp § 8. En ambos SDK, el punto de conexión de la ventana de transición, el rango de Tick de la fuente de ambos candidatos, la repetición de las ventanas entre sí y la integración con el modo de salida.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. En la siguiente línea se trata de la replica y la integración de los alimentos conservados de la Región Realizada. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-comp編集マップ"></a>
## 2026-11-27 — M1 Production Audio Comp Mapa de edición

- 5.4.0 de producción 0.7 `audioComp51`、`audioCompRegion51` Y heredado Take/Comp se ha visto el § 5·§ 6. Los dos SDK son almacenados en la lista de audiovisiones de Comp cubiertas entre todas las zonas, las referencias de la Región candidato y el paquete interior de la zona, la fuente y la fuente sin integración.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, verás el punto de conexión, la gama de candidatos y el modo de salida de la ventana de transición. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のproduction-audio-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Production Audio Take Group Ancar y los padres

- 5.4.0 de producción 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` Y heredado Take/Comp se ha visto el §3·§4. Compartir la cruzada de la ancaria Section, la solución en el grupo de referencia de los padres y la prueba de ciclo con Core MIDI en ambos SDKs.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de las fronteras de referencia y de transición del mapa de edición de Audio Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の保存済みproduction-audio-visit上書き"></a>
## 2026-11-27 — M1 de Production Audio Visit.

- 5.4.0 de producción 0.7 `audioTakeGroup51`、`takeVisitSelection51` Y heredado Take/Comp se ha visto el § 9.1. En ambos SDKs, también se verifica la escritura de audio comp almacenada en otro Plan/Visit limitado. En Core y Audio compartieron la unidad del grupo y el análisis entre las zonas de fuente.
- Corregido la referencia de los asistentes de las zonas sonoras que se habían compartido entre las zonas de fuente, y el general de Visit y el Tick de la imagen se convirtieron en una variable diferente. D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados.
- No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la ancaria Sección del Grupo Audio Take, las referencias de los padres y el mapa de Audio Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の保存済みcore-midi-visit上書き"></a>
## 2026-11-27 — M1 en el Cor MIDI Visit.

- Física 5.4.0 `takeVisitSelection51` Y el manual de integración heredado Take/Comp se ve § 9.1. En ambos SDK, el seguimiento fija verifica la intersección entre el plan/visit limitado, la repetición de los grupos, la referencia comp y la zona de fuente. La solución de las zonas de fuente se comparte con la actual audiovisiva.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se aplicará un análisis equivalente a la escritura almacenada de Production Audio Take Group. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Core MIDI Take Group Ancar y los padres

- Física 5.4.0 `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` Y el manual de integración heredado Take/Comp se ha visto §3·§4. En ambos SDK, la solución de referencia de la anchura y la intersección entre las zonas de fuente, la referencia de los padres y el ciclo dentro del grupo.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la verificación de las referencias escritas en Visit durante el tiempo de almacenamiento, incluido otros planes limitados. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-takecomp-clip重複"></a>
## 2026-11-27 — M1 Core MIDI Take/Comp Clip Reproducción

- Física 5.4.0 `clip`、`midiTake51`、`midiComp51`、`midiTakeGroup51` En el manual de la integración, se ha visto Take/Comp §3, §4, §6.
- En las entradas de visado fijas de ambos SDK, se verifica la repetición de los candidatos dentro del mismo Take, la salida dentro del mismo Comp, entre los grupos del mismo Track, y el intervalo medio abierto del grupo y del clip no asociado. Mantener el orden de conservación.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de Sección Anker, Parental Take referencia y circulación, y la verificación del significado de la salida de comp restante. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit入口bank-select"></a>
## 2026-11-27 — M1 de entrada de visado permanente Banco Seleccion

- Física 5.4.0 `controlChangeEvent`、`programChangeEvent` Y el manual de integración heredó Core § 86, § 92. En ambos SDK, cada cambio de programa de entrada conecta los CC 0 y 32 que preceden la misma ruta lógica para distinguir el conflicto entre la falta y la orden.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la repetición de las zonas de clips entre Take y Comp y la verificación del significado de la salida de Comp restante. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit入口midi値"></a>
## 2026-11-27 — Valor MIDI de entrada de visado fijo de M1

- Física 5.4.0 `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` Y el manual de integración heredó Core § 86, § 92. En las entradas de ambos SDK, se reportan los valores de entrada finales de la ruta lógica y cada parámetro, tratando el conflicto de la clave de orden máxima como desordenado.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. El Banco selecciona y modifica el programa, así como la verificación del significado de la salida de Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit入口midi順序キー"></a>
## 2026-11-27 — M1 Visita de entrada MIDI clave de orden.

- Se ha visto la definición del evento MIDI sujeto de 5.4.0 y el manual de integración de la herencia Core §86 §92. Los dos SDK reportan las claves de orden de CC, Program Change y Pitch Bend registradas en las entradas entre las zonas de la serie para distinguir entre el conflicto y el no resuelto en la misma ruta lógica.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la verificación del significado de la salida comp que queda y el estado explicado en la entrada. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit-midi論理経路"></a>
## 2026-11-27 — M1 Visit MIDI Ruta Lógica Fasta

- Física 5.4.0 `midi`、`midiBus`、`trackMidi` Y el manual de la unificación heredó Cor § 82-84, § 92, § 96.
- En el alerta de estado inicial de ambos SDK, informar el estado de referencia y los canales de eficacia del bus lógico. Mantener el valor de almacenamiento de los eventos y complementar la ignorancia de un solo canal Track. Los puertos físicos y el estado de los equipos se mantienen sin resolver.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizó la realización y publicación de pruebas y pruebas de SDK. A continuación, se trata de la orden de los acontecimientos explicados en la entrada Tick y la verificación del significado restante de la salida Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと明示的無音"></a>
## 2026-11-27 — M1 Core MIDI Comp NoteLink y sin sonido claro

- Física 5.4.0 `takeNoteLink51` Y en base a la herencia del manual de integración Take/Comp §6·§7, los dos SDK revisan la intersección entre ambos extremos y grupos de enlace de notas, la puerta de salida y la zona sin sonido.
- D6-111, el rango de respuesta, la API y los ejemplos de confirmación actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de MIDI Bus y la solución de los canales, el estado inicial explicado y la verificación del significado restante de la salida de comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のcore-midi-compマップ検査"></a>
## 2026-11-27 — M1 Core MIDI Comp mapa de prueba

- Física 5.4.0 `midiCompRegion51` Y el manual de integración heredado Take/Comp se ha visto § 5.
- En la ficha de visado fija de ambos SDK, se verifica la prohibición de referencia de la cubierta de todas las zonas, orden de almacenamiento, la pertenencia a Take/Clip de la fuente y el paquete interior de las zonas, silence.
- D6-111, el rango de respuesta, API y los ejemplos de confirmación para desarrolladores actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de los enlaces de notas y el examen de anonimato explícito, la ruta MIDI y el diagnóstico inicial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の外部midi初期状態の警告"></a>
## 2026-11-27 — M1 alerta de estado inicial de MIDI externo

- Física 5.4.0 Core `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` Y se ha visto las reglas de pronunciación y corte en Visit fijo del manual de integración.
- En las entradas de visado fijas de ambos SDK, los eventos objeto que se han encontrado antes del inicio de la zona de serie se vuelven separados como alerta para el estado inicial MIDI externo. La lista de eventos de Tick y el original se mantienen.
- D6-111, API, alcance de respuesta y ejemplos de confirmación para desarrolladores actualizados. No se realizaron pruebas y pruebas de construcción. A continuación, se trata de la referencia y verificación de las zonas del mapa de comp y de la visualización de los caminos MIDI explicados y el estado inicial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の固定visit-clip-choice選択"></a>
## 2026-11-27 — M1 Visión Clip Choice Opción

- Física 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` En el manual de la unión, se ha visto la herencia del Cor § 67, § 77.
- En ambos SDK se trata de los candidatos actuales y null para mantener el estado de activación de los clip al almacenar. Si varios grupos se refiere a un clip no actual o similar, el seguimiento fijo correspondiente se reportará como inadecuado.
- D6-111, el rango de respuesta, API y los ejemplos de confirmación para desarrolladores actualizados. No se realizaron pruebas y pruebas de construcción. A continuación se trata de la verificación del estado inicial de MIDI externo y el significado de la salida de comp. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1の固定visit-core-midi-comp選択"></a>
## 2026-11-27 — M1 Visit Core MIDI Comp

- Física 5.4.0 Core `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` Y la herencia del manual de integración Take/Comp se ha visto § 6, § 9.1.
- Cuando se almacenan en las entradas de visado fixas de ambos SDK, Comp, Plan/Visit Comp diferente, resuelve la anécdota explícita y trata el portal de notas de los clips reactivados y las referencias MIDI. Mantener la bandera original y conservada.
- D6-111, el rango de compatibilidad SDK, API y los ejemplos de confirmación para desarrolladores actualizados. La construcción, el tipo de prueba, los ensayos, las pruebas de confirmación, el procesamiento de voz y la divulgación no se han realizado.
- A continuación, se trata de la solución de selección de Clip Choice por Cor §77 heredado, el estado inicial MIDI externo y la verificación del significado de la salida de Comp. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のfixed-visitノートゲートとmidi参照"></a>
## 2026-11-27 — M1 Visit Notes de la puerta y MIDI

- Se ha visto la definición de Core Track, Clip, Notas y MidiEvent de 5.4.0 y la pronunciación, conexión y corte en el manual de integración de Visit.
- Investigar las puertas de Tick especificadas y las referencias MIDI en ambos SDK, y distinguir la continuidad, el corte, las probabilidades condicionadas y las notas no activas que se encuentran en las zonas consecutivas. Los objetos de Core Take/Comp y Clip Choice se encuentran en la lista no compatible de este informe.
- D6-111, API, manual y ejemplo actualizado. No se han realizado pruebas, pruebas, sonidos, ejecuciones y publicaciones de la salida MIDI.
- La próxima vez se tratará de la salida Take/Comp de Limited Visit, Clip Choice y MIDI inicial. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1の有限visit-core-track入力条件"></a>
## 2026-11-27 — Condiciones de entrada limitadas de M1 Visit Core Track

- Confiesto 5.4.0 Core 5.4.0 performancePlan VisitPart Track.enabled Definición y Manual Integrado de la Independencia de Visit, Canales de producción y fuentes de sonido.
- En ambos SDKs, la lista de visado limitada de Track devolve el estado de validez, la política de implementación parcial/definida, los canales de respuesta y la bandera solo-master de la ruta. Score trabaja de forma independiente entre las entradas y la región de producción.
- D6-111, API, manual y verificación de los ejemplos actualizados. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación no se realizan.
- La próxima vez se tratará de la efectividad de los clips en Fixed Visit y de los límites de pronunciación y corte de los eventos Notes/MIDI. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の有限visit内tickとproduction再生前提の合成"></a>
## 2026-11-27 — M1 Limited Visit en Tick y Production Reproducción Principios de síntesis

- Se ha visto la herencia de 5.4.0 fijo Take/Comp §9.1 y Production reentrada §24.1–3.
- En ambos SDK, Visit relativo Tick fue grabado en el original SourceTick, y seleccionado Comp un Tick y el estado de Production de ese momento se agregó a la misma imagen. Sólo escribe el mute de almacenamiento de la Región de administración al leer y mantener la automatización y los datos de almacenamiento de la Región ordinaria.
- D6-111, API, manual de desarrolladores y ejemplo actualizado. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y divulgación.
- La próxima vez, los términos de entrada de la marca de Score derivada de Limited Visit serán rastreados independientemente de Production Region. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のsolosolosafeソース選択"></a>
## 2026-11-27 — Selección de fuentes solo/soloSafe para M1

- La herencia del manual de integración 5.4.0 establece la producción §22.1–3 y registra su posición como el candidato de elección portátil antiguo en el proyecto 6.0.
- En ambos SDK se solicita el acceso de la salida de Tick y el sando de activación a solo bus, y refleja los solo y soloSafe de track/audioTrack. Después de la elección, los candidatos de ruta maestro y los candidatos de señal clave se reportan y no se determinan los signos reales ni las fuentes auditivas.
- D6-111, API, manual de desarrolladores y actualización de los ejemplos de confirmación. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y divulgación.
- La próxima vez se combinará el estado de producción de la selección, la posición de fuente y el estado de producción de la marca limitada en una lista de límites. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の指定tickの出力センドサイドチェーン"></a>
## 2026-11-27 — Cadenas laterales de salida de Tick de M1

- Se ha visto el manual de la herencia de 5.4.0 de la integración de la producción de las reglas mute, lateral y automática y la descripción de los candidatos en el § 22.3.
- Añade las condiciones locales de la cadena de entrada/send/side del informe Tick especificado para ambos SDK. Conexión de centrenabled, mute, followMute, dispositivo enabled y comprobar el logro maestro de la ruta de salida de voz. Si la clave está disponible según las condiciones, normalmente no se añade a la ruta de salida.
- D6-111, API, manual de desarrolladores y ejemplo actualizado. La construcción, el tipo de prueba, los ensayos, las pruebas de confirmación y el procesamiento de voz no se realizaron.
- La próxima vez se abordará la diferencia entre la elección de fuente de Solo/SoloSafe y la disponibilidad de las señales laterales y host. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1の指定ソースtick再生前提"></a>
## 2026-11-27 — M1 de la fuente designada Tick Replay Principios

- Figura 5.4.0 Heredado Producción de la automatización Take/Comp selecciona el tiempo de almacenamiento y se ve la regla de Docs/PORTABLE_DSP.md §2 válida/Bipas.
- A ambos SDK se añadió una síntesis dedicada a la lectura y el control de la región/canal mutado de la opción de almacenamiento de Tick de fuente única. Revisa el muto de la Región ordinaria y la predicción de activos directos del dispositivo que se ha activado dinámicamente. El canal mute informará independientemente de las necesidades del activo.
- D6-111, API, manual y actualización de los ejemplos de confirmación. La introducción de la dependencia, la construcción, el tipo de prueba, los ensayos, el procesamiento de voz y la divulgación no se realizan.
- La próxima vez, rastrear las condiciones de ruta de eficacia, incluyendo el valor de validez del sando y el followMute de la cadena lateral. La versión oficial de los estándares SDK no está completa.

<a id="2026-11-27--m1のソースtick-productionオートメーション"></a>
## 2026-11-27 — Automatización de la producción Tick de la fuente M1

- En el manual de integración 5.4.0 estándar, vea la Automación de Producción y los Artículos 24.3, Reglas de Control de Take/Comp y la Automación de Producción 0.7.0.
- En ambos SDK devolver el punto, el mantenimiento y la subdirección lineal y los valores estáticos de SourceTick. Explicar los valores del dispositivo opaco antes del punto inicial o fuera de la zona de la región, rechazando la incertidumbre de los objetos, la desacuerda de los puntos de la raíz, el tipo y el campo de valores.
- D6-111, API, manual y actualización de los ejemplos de uso. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y divulgación externa.
- La próxima vez, el valor evaluado se combina con la selección de los canales/regiones y los dispositivos para cumplir con las condiciones de reproducción del momento especificado. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のnative位相とフレーム窓枯渇"></a>
## 2026-11-27 — M1 Native y la ventana de marco se extinguen.

- Take/Comp de 5.4.0 estándar §9.1, el manual integrado ha visto el antiguo Production §24.2, Core 5.4.0 ritmo, Production 0.7.0 audioSource. El estado de los antiguos candidatos se registró en el D6-111.
- En ambos SDK se acumula el ritmo original desde el inicio de la Región, y se reportan las posiciones de marco ideales en el modo nativo y la extinción de las ventanas de declaración. El análisis de los números racionales de Binary 64 BPM es un cálculo que explica la velocidad desconocida, la falta de metadatos y el límite superior de precisión.
- D6-111, API, manual de desarrolladores y los valores de espera actualizados. La construcción de SDK, la prueba de tipo, los ensayos, las pruebas de confirmación, el procesamiento de voz y la divulgación no se realizaron.
- La próxima vez se trata de la evaluación de la fuente Tick de la automatización de producción y de los valores de los dispositivos no resoltos antes del primer punto. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のvisit境界とfitモードの理想フレーム位相"></a>
## 2026-11-27 — M1 y el límite de visidad y el modo de fío ideal.

- Se consultaron Take/Comp §9.1 y «Performance Plan re-entry» §§24.1–2 de Production en docs/COMPLETE_MANUAL.md de 5.4.0, y audioRegion de Production 0.7.0.
- En ambos SDK se reportan las zonas de fuente originales, el Tick relativo dentro de Visit, la secuencia, el corte y el comienzo de Visit. Utilizar la posición original de la región para calcular el puntuación exacto de la posición del marco ideal en el Tick Offset y el modo de fitness para la evaluación de los alimentos. El modo nativo devolverá la ventana del marco original.
- D6-111, API, manual de desarrolladores y actualiza los valores de espera. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez se acumulará el ritmo de la fuente original por el modo native y se determinará la extinción de la ventana de marco. Se trata de la automatización de producción de SourceTick. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の自由ライブcomp選択"></a>
## 2026-11-27 — M1 libre de comp libre elección.

- Se ha visto la herencia de los docs/COMPLETE_MANUAL.md de 5.4.0 fixos Take/Comp §9.2 y la producción 0.7.0 takeLiveSelection51 y takeLiveCandidate51.
- A continuación, se incluye la opción Fixed, Manual, Cycle, Random, Weighted. Identificar el candidato, el peso y la entrada de host. Si no hay el número de inicio necesario o el valor de selección, o si no se encuentra el Comp especificado, se devolverá la opción de tiempo de almacenamiento con motivo. No se puede iniciar, actualizar la bandera de almacenamiento o modificar el Visit Limitado.
- D6-111, API, manual de desarrolladores y ejemplo de código actualizado. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez, se seguirá tratando el límite de conexión, corte y hora de fuente de Limited Visit, explicando las condiciones de procesamiento de reproducción. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1の有限visitと音声compのソース区間"></a>
## 2026-11-27 — M1 Limit Visit y Audio Comp.

- Se ha visto la herencia Take/Comp §9.1–2 en los docs/COMPLETE_MANUAL.md de 5.4.0 fija, el plan de rendimiento Visit de Core 5.4.0, el plan de rendimiento Visit de Production 0.7.0, el plan de rendimiento Visit Selection 51 y el plan de audio TakeGroup 51.
- Se añadió un API que especifica el Plan/Visit limitado a ambos SDK. Diferenciar las selecciones y sonidos de escritura expresa y almacenamiento, y proyectar la salida real de Región y Comp de selección habitualmente entre las zonas de fuente no consecutivas. Establece un límite de límite en el número de cruces y los datos no cambian en el momento del almacenamiento.
- D6-111, API y manual de desarrolladores actualizado. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de los ejemplos de confirmación, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez, examinaremos la política de elección en vivo libre y trataremos el estado de fuente, la posición y la automatización en los límites de Visit. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のネイティブ装置状態と保持レンダー"></a>
## 2026-11-27 — M1 estado del dispositivo nativo y el render de mantenimiento

- Se ha visto los reglamentos de estado del dispositivo heredado de docs/PORTABLE_DSP.md de 5.4.0, docs/PORTABLE_DSP.md §2·§13, docs/COMPLETE_MANUAL.md, StateAssetId de Production 0.7.0 y RenderAlternative de Portable DSP 1.0.0.
- En ambos SDK se informa de la necesidad de usar pluginState en el estado del dispositivo y la vinculación, la elección native al almacenar. El rango de retención se combina con el pino de producción, el dispositivo, el gráfico, el activo, el canal de fuente de la región y el rango de Tick, y incluye la selección de la región en el momento de la retención.
- D6-111, actualización de API, ejemplos de uso y manual. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de casos de uso, procesamiento de voz y divulgación.
- La próxima vez se tratará de las reglas de selección de Limited Visit y de elección en vivo. La reproducción real, la configuración de los renderes alternativos y el control completo de la detección de la señal original, los estándares oficiales y el lanzamiento de SDK no están completados.

<a id="2026-11-27--m1の保存時audio-region選択と素材前提"></a>
## 2026-11-27 — M1 en la hora de almacenar Audio Región elección y la predicción de activos

- En los docs/COMPLETE_MANUAL.md de fija 5.4.0, la herencia Take/Comp "Materialized output, saved flags and atomicity" § 6, Production 0.7.0, audioRegion, audioTakeGroup51 y audioComp51 se ha visto.
- A la condición de reproducción de ambos SDK al almacenar, se añadió un examen directo de los activos de la salida realizada de la Región no mutante ordinaria y el Comp selectivo. Diferenciar las regiones comunes de salida y mutado del candidato y no selectivo, y reportar las contradicciones de la bandera de referencia y de conservación. DSP combina los resultados de los dispositivos existentes.
- D6-111, API, manual y ejemplo de actualización. No se han realizado edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, procesamiento de voz y publicidad en GitHub.
- La próxima vez, se combinará el estado del dispositivo de los vendedores nativos y la historia de los vendedores alternativos, y luego se tratará de la elección Visit/Live y las condiciones horarias. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproduction宣言ルーティング"></a>
## 2026-11-27 — M1 Proyección de declaración de ruta

- Se ha visto la regla de salida y cadena lateral de producción heredada de docs/COMPLETE_MANUAL.md de 5.4.0 fijo y la regla de salida y cadena lateral de schema/ostf-production-session-0.7.schema.json de canal y cadena lateral de conexión.
- En ambos SDK se reportan los gráficos de declaración que conectan la salida, el sando y la cadena lateral. Recuerda las diferencias entre la referencia y la propiedad del dispositivo y los tipos de objeto, y examina el ciclo de declaraciones 5.4, incluido el borde de la configuración inadecuada. No se evalúa la ruta en el momento de su ejecución.
- D6-111, API referencia, manual de desarrolladores y ejemplo de uso actualizado. La construcción, los testes de tipo, las pruebas, los casos de uso y la publicación no se realizaron.
- La próxima vez que el modo de render elegido y la Región de audio real identifican las condiciones de reproducción en la guía y diferenciar con los activos alternativos que sólo se conservan. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のproductionスロットと必須サイドチェーン"></a>
## 2026-11-27 — M1 Production Slots y la cadena lateral obligatoria

- Se ha visto los reglamentos de la cadena lateral del dispositivo de producción heredados en el documento de 5.4.0/PORTABLE_DSP.md §2–3, docs/COMPLETE_MANUAL.md, y el canal/connección de la cadena lateral en el documento de producción 0.7.0.
- En ambos SDKs, se utilizan DeviceIds para identificar las rutas de los dispositivos portátiles y combinar la amplitud de gráficos de efecto/utilidad. Verificar la respuesta exacta, la fuente de voz, la anchura, la repetición y la desactivación de targetPortId y reportar los portos necesarios que no tienen una conexión efectiva.
- D6-111, API, se añade al manual de desarrolladores. La construcción de SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación no se realizan.
- La próxima vez que se integra la dependencia de la ruta de salida de Production, el sando y la cadena lateral para verificar los requisitos de reproducción en el ciclo y la elección. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のdsp型付き接続と瞬時循環"></a>
## 2026-11-27 — M1 con conexión de tipo DSP y ciclo instantáneo.

- Ver las definiciones de los nodos de docs/PORTABLE_DSP.md de 5.4.0 fijo §3–4 y schema/ostf-portable-dsp-1.0.schema.json de Canales, InputPort y Conectar.
- En ambos SDK, se verifica el tipo de señal y la anchura del gráfico selectivo, el punto final y el puerto con nombre, la entrada obligatoria y la conexión de la fuente de salida. Se detecta el círculo sobre todos los nodos, a excepción de la dependencia instantánea en la zona que entra en el retraso del marco positivo. Los antepasados usan la línea original.
- Añadió los valores de espera a D6-111 y el manual API. La creación de fuentes y las referencias únicamente, la construcción, los testes de tipo, los ensayos, la ejecución de ejemplos, el procesamiento de voz y la divulgación externa no se realizan.
- La próxima vez, conectar el canal de Production con la ancho de slot del dispositivo seleccionado para comprobar la ancho de port ID y la entrada obligatoria de la cadena lateral. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のportable-dspデバイス選択と出力依存"></a>
## 2026-11-27 — M1 Portable DSP elección de dispositivos y dependencia de salida

- Conocer las definiciones de los docs/PORTABLE_DSP.md de 5.4.0 fijo §2–4·§11.2, Production 0.7.0 dispositivos y DSP 1.0.0 portable conexión y reproductor de muestras.
- A ambos SDK se añadió una selección portátil estática y un gráfico de identificación, roles y pino de producción, el punto de conexión y la prueba de la salida de gráfico, y una lista de ancestros de la salida. De acuerdo con la evaluación de todos los nódulos de 5.4, las referencias a los activos en el gráfico de selección no se cortan en los ancestros de salida. También se mantendrá en el bipas. También se inspecciona la zona de rolla de declaración del jugador de muestras.
- D6-111, API, manuales y ejemplos de uso actualizado. Sólo confirmar la fuente. No se realizan edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos, decodificación de voz y publicidad externa.
- La próxima vez se examinará el tipo de señal y la anchura del punto final, excepto el puerto obligatorio y el retraso. A continuación, se amplía el alcance de los canales de producción y la cadena lateral. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のdsp素材メタデータとグラフ範囲"></a>
## 2026-11-27 — M1 DSP activos metadatos y rango de gráficos

- Se ha visto la definición de docs/PORTABLE_DSP.md de 5.4.0 fijo §9.3·§11.2, Definición de kernel-SamplePlayerNode-Graph de DSP 1.0.0 Portable, y la definición de audioSource de Production 0.7.0.
- En ambos SDK, el director de declaración del factor FIR externo, el reproductor de muestras y el audio IR examinan la zona de rango de canal de fuente y informan sobre el estado de vinculación como resultado independiente. Se añadió un ID gráfico DSP a la referencia de activos directos y se añadió una lista de ID gráficos al caso de uso.
- D6-111 y el manual de API y desarrolladores. Sólo con la confirmación de la fuente, la instalación dependiente, el edificio SDK, la prueba de tipo, los ensayos, la ejecución de ejemplos, la decodificación de voz y la publicación no se realizan.
- La próxima vez, siga la selección de los renderes del dispositivo Production y el gráfico de las líneas internos para comprobar el cierre de los activos por operación. También se añaden las zonas de rolda del jugador de muestra al objeto de la prueba. La fecha de lanzamiento de los estándares oficiales y SDK no está completa.

<a id="2026-11-27--m1のexpressionportable-dsp素材参照"></a>
## 2026-11-27 — M1 Expresión y portátil DSP activos.

- Se ha visto el vocabulario, la corrección y la prueba de cada esquema de 5.4.0, docs/MUSICAL_EXPRESSION.md, docs/PORTABLE_DSP.md, docs/PACKAGE_AND_MIGRATION.md §3–5, y el vocabulario de cada esquema de 1.0.0, FIR, el reproductor de muestras y el sonido alternativo.
- Los resultados de la prueba OSTFP de ambos SDK incluyeron el referente JSON Pointer, el documento objeto, el tipo de activo, el ID y el estado de vinculación. No declarado, desacuerdo de género, no vinculado, Producción sin Producción sin Pin. La contradicción entre el Pino y la realidad se niega como siempre.
- D6-111 se registra la diferencia entre los puntos de referencia de la prueba y la operación dependientes de cierre. Mostrando los resultados de referencia en el caso de uso y añadiendo las expectativas que se utilizan para el caso de DSP fijo. No se realizaron pruebas y pruebas de construcción.
- La próxima vez, uniremos los datos de muestra del factor y de la producción con el punto de referencia y limitaremos el rango a los gráficos y activos que se necesitan para el tratamiento. El SDK y el estándar oficial se están preparando.

<a id="2026-11-27--m1の素材台帳とreproducibility依存関係"></a>
## 2026-11-27 — M1 de la dependencia de los activos y Reproducibility

- Se ha visto el esquema de dependencia de recursos y procesamiento de docs/PACKAGE_AND_MIGRATION.md de 5.4.0, docs/PACKAGE_AND_MIGRATION.md §3–5, docs/REPRODUCIBILITY.md, la regla de vinculación de activos en los paquetes hereditarios, y el esquema fijo de core-producción-generación-expresión-DSP-reproduccibilidad.
- En ambos SDKs, si no está vinculado a Manifest, se verifica la repetición de ID, el locatario, el tipo y el uso, y los datos bits necesarios para cada documento. devolver la declaración sin vinculación. La dependencia de los recursos de Reproducibility verifica la existencia, reproducción y circulación dentro del mismo registro.
- En D6-111 se registran los retos de la imaginación y los retos de la imaginación de Production renderedAudio/Manifest. Se añade un ejemplo de confirmación con un activo core no vinculado. No se realizaron edificaciones, pruebas de tipo, pruebas, ejecución de ejemplos y divulgación.
- La próxima vez, rastrear los activos que se refiere realmente en Express y Portable DSP y identificar la dependencia necesaria para la operación. La preparación para el lanzamiento de todos los paquetes dependientes, los estándares oficiales y los SDK continúan.

<a id="2026-11-27--m1のunicode-zipパス比較"></a>
## 2026-11-27 — M1 Unicode ZIP Paso Comparado

- Se ha visto el manual de herencia de 5.4.0 fijo "OSTF Project Package 1.1" § 2, Manifest 1.4.0 #/$defs/path, Unicode 15.0.0 CaseFolding y UAX #15.
- A ambos SDK se añade un UTF-8 con 11 bits, un valor de escala de Unicode 15.0.0 y una prueba de NFC, un conflicto de nombre por un cuadro de caso fijo y una prueba de archivos ancestrales. Los nombres del centro y del local son vivos, y el Manifest coincide totalmente.
- Verificó las versiones de datos de Unicode en CPython de la banda y generó los datos comparativos de ambos idiomas en tools/build_unicode_paths.py. Los permisos de Unicode se incluyen en cada SDK. La construcción, la prueba de tipo, la prueba de unidad, el caso de uso y la prueba de conformidad de SDK no se realizaron ni se publicaron.
- La próxima vez se tratará de la declaración de los recursos de las compañías y la dependencia no resolvida, revelando el cierre de la dependencia de los activos. Otros códigos de ZIP, adicionados campos y variables de ZIP64, la verificación completa del compañero, los estándares oficiales y los preparativos para el lanzamiento de SDK están en curso.

<a id="2026-11-27--m1のmanifest構造と補助文書の照合"></a>
## 2026-11-27 — M1 Manifest estructura y documentos de asistencia.

- Fixa 5.4.0 schema/ostf-package-manifest-1.4.schema.json Routes, cada descriptor, allOf, docs/PACKAGE_AND_MIGRATION.md §1–2, ubicación de los documentos auxiliares del manual de herencia, y ver el identificador de la ruta para cada formato auxiliar.
- A ambos SDK se añade un análisis SHA-256 de manifiesto 1.4.0 cerrado, clave obligatoria, tipo arbitrario y activo externo. Los documentos auxiliares de Generation Exchange 1.0/1.1, Efficient Exchange 1.0, Implementation Profile 1.0 y Lite 1.0 se mantienen ininterrumpidos en relación con la función, la declaración y el identificador de la entidad.
- Actualizó el documento D6-111 y SDK, y agregó ejemplos de que los identificadores de formato no coincidían si el hash coincide como caso de confirmación de la creación del autor. La introducción de la dependencia, el edificio, los testes de tipo, las pruebas, la ejecución de los ejemplos, la publicación externa no se realizó. El formato 6.0 y el SDK no están listos para su lanzamiento.
- A continuación, seleccione la definición y la versión de datos de la casilla que se utiliza para la comparación de los pases ZIP de Unicode, y compila ambos SDKs. Los campos adicionales y las pruebas de significado de los compañeros, la dependencia de los activos se detiene.

<a id="2026-11-27--m1のデータディスクリプタとzip64"></a>
## 2026-11-27 — M1 y ZIP64

- Física 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` § 1 y `docs/COMPLETE_MANUAL.md` En base a los herederos de "OSTF Project Package 1.1" §2, PKWARE APPNOTE §4.3.9, §4.3.14–16 §4.5.3 se implementó el proceso que se conecta a los discriptores de datos, independientemente de la presencia de firmas en ambos SDK. El directorio central, el CRC, el director de almacenamiento y el director de desarrollo solo se acercan.
- Un solo disco con una longitud fija de ZIP64 registro de terminal, locator, miembros de 0x0001 campo adicional, discriptor de 64 bits añadido. Mantener el límite de los números y la prueba de rango antes de la implantación. Unicode pas, otros campos adicionales, terminales ZIP64 variables y varios discos no están sujetos. Actualizado el D6-111.
- `examples/sdk/author_ostfp_descriptor.py` Añadió pequeños ejemplos de generación de entrada ZIP32 y unidad de miembro ZIP64. Sólo el código, la especificación y la creación de documentos y la confirmación de fuentes. La ejecución de SDK y el caso de generación, la construcción, los testes de tipo, los testes, la verificación de la conformidad y la divulgación no se realizaron.
- La próxima vez, se verá los documentos de campo de objetos cerrados y conocidos de Manifest 1.4.0 en ambos idiomas. A continuación, se trata de la comparación de los pases de Unicode y el cierre de la dependencia de los activos y compañías. El SDK y el estándar oficial no están listos.

<a id="2026-11-27--m1のostfp読込m2の参照検査score投影"></a>
## 2026-11-27 — M1 OSTFP de la lectura, M2 de la prueba de referencia, proyección de puntuación

- La base está estable 5.4.0. `docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` En su herencia "OSTF Project Package 1.1" §2-6 y las reglas de referencia de la canción de Core,`docs/SDK_CONTRACT.md` 2 a 4 y 6 y 8.`schema/ostf-package-manifest-1.4.schema.json`、`schema/ostf-5.4.0.schema.json`、`schema/ostf-production-session-0.7.schema.json` y las compañías actuales.
- A ambos SDK se añade la conexión de miembros del directorio central ZIP32 y el encabezado local, Stored/Deflate, CRC-32, el número de miembros de archivo y el límite de expansión, Manifest 1.4.0 y Core 5.4.0. SHA-256 y el director del activo, para resolver la vinculación exhaustiva con el pasaporte de documento, tipo y ID. Mantener una línea de bytes completa de los ZIP y de cada miembro, revelando documentos ininterrumpidos y activos externos no resueltos.
- Comenzar con M2 y comprobar las referencias a los documentos melodías track y lyrics desde los metadatos de la canción. Como la primera ruta de Converter, se añadió una proyección de puntuación a Core 5.4.0, que deja la lista de antiguos OSTFP y los miembros perdidos. La edición, la conversión de Lite y la transición de la versión anterior no se han implementado.
- En D6-111 se registran las reglas de comparación de Unicode Pass y el alcance de la función ZIP. La implementación actual se limita a un solo disco ZIP32 sin pases ASCII, campos adicionales y discriptores de datos. La versión de SDK y el identificador de formato de los documentos nativos se mantienen.
- El trabajo se realiza únicamente para la lectura de materiales fiables, esquemas y fuentes locales, el código, documentos y ejemplos de uso. La instalación de SDK, la construcción, el tipo de prueba, los ensayos, la ejecución de ejemplos, la verificación del esquema, la interoperabilidad y la ejecución de DSP y AI no se han realizado. GitHub y el paquete no están disponibles.
- La próxima vez, un detector de datos firmado / sin y un pequeño caso fijo de ZIP64 se ajusta a las especificaciones, ampliando el examen topológico de ambos SDK. A continuación, se trata de una estructura Manifest completa, Unicode pas, el significado de la compañía y los requisitos de procesamiento obligatorios, el cierre de recursos. M2 aumentará el control de referencia y tiempo en Core para implementar una edición limitada sin que los hechos viejos sean transferidos. C++/Rust es la prueba de los límites de host y el código real del estudio. La versión oficial del SDK 6.0 no está disponible.

<a id="2026-11-26--m0完了m1の入力検査と原本保存"></a>
## 2026-11-26 — M0 completado, M1 de entrada y registro original.

- `python` y `py` No se puede usar el PowerShell. `Get-FileHash` y `Expand-Archive` Se utilizó. SHA-256 de ZIP fija, largo y 89 archivos desplegados, todos los SHA-256 de largo y número total de archivos `baseline.lock.json` Concordo con él. El ZIP no ha cambiado.
- La base en 5.4.0 es `reference/ostf-5.4.0/` y `docs/SPECIFICATION.md` §1–3、`docs/SDK_CONTRACT.md` 2 a 4 y 8 a 9,`docs/IMPLEMENTATION_PROFILES.md` 3o y 6o,`docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` El heredero de la OSTFP §1–2,`schema/ostf-5.4.0.schema.json` y la ruta. `song/timeline/harmony/lyrics` La definición. El siguiente Manifiesto. `schema/ostf-package-manifest-1.4.schema.json` Ver la referencia.
- A TypeScript y Python se añadió el nombre de la canción Core 5.4.0, el PPQ, el límite de entrada, la prueba de las claves duplicadas, los números y las colecciones obligatorias, los ejemplos de almacenamiento original y la prueba de los header anteriores de OSTFP. El control de entrada para Validator y la base común para la retención de bajas que también se utilizan en el Converter, y la conversión interforma no se ha realizado.
- En D6-110 se planteó el significado de los resultados de la prueba, la determinación de la conformidad, la conservación original y la conversión. La API de SDK, el manual de desarrolladores y los ejemplos de manual de referencia de todo el 5.4. El formato nativo de 6.0 y el identificador de esquema no están confirmados.
- De acuerdo con las instrucciones de inicio, la instalación de SDK, la construcción de tipo de prueba, la ejecución de muestras de prueba, la verificación de esquemas y la ejecución de DSP y AI no se han realizado. El comando Git no se puede utilizar, y este folleto se encuentra directamente debajo de `.git` No se pudo confirmar. No se realizó la divulgación externa.
- A continuación, unir el directorio central de ZIP con el encabezado local y limitar el número de miembros, pasos, formas de compresión y tamaño antes de la implementación. Lea el Manifest 1.4.0, verifica la coherencia entre las declaraciones y los datos reales y luego publica los resultados y los activos. A continuación, se procede a la completa estructura y verificación de referencia de Core y la transformación clara de Lite. C++/Rust se inicia después de verificar el código real y las condiciones de conexión de Studio.

<a id="2026-11-26--starter-010の作成"></a>
## 2026-11-26 — Creación del paquete inicial 0.1.0

<a id="実際に作成したもの"></a>
### Lo que realmente creó.

- 5.4.0 ZIP y datos de identificación de bytes de los archivos de almacenamiento ZIP/89 originales.
- 6.0 de desarrollo del draft, 19 esquemas de herencia y plan de juicio.
- TipScript/Python es un pequeño formato SDK y pruebas de uso para el futuro.
- Reglas de desarrollo de Codex, promptos iniciales y reiniciados, plan de desarrollo gradual.
- herramientas de ayuda para desarrollar los materiales estándar, herramientas de embalaje ZIP para la distribución de fuentes.

<a id="実行の記録"></a>
### El registro de la ejecución.

Leemos los materiales, creamos documentos y fuentes, calculamos la información de identificación de bit de los materiales estándar, realizamos una lista de archivos para la distribución y creamos ZIP. La identidad de los ZIP estándar se basa en la información de identificación de empleo conservada.

No se realizan servicios de instalación, construcción, prueba de tipo, verificación de esquemas, DSP rendering, generación y intercambio de AI de SDK. No hay resultados para implementar la herramienta de implementación de los materiales estándar en el entorno Codex del usuario.

<a id="現在の未完了範囲"></a>
### El alcance actual no completado.

Configuración de formato nativo 6.0, 17 tipos de API de contrato SDK de música, descarga y almacenamiento de SDK de 5.4 Core/OSTFP, conversión mutua, verificación del significado de la música, procesamiento real de DSP y generación, integración en el estudio y publicación remota no están completadas. El procesamiento de la columna de bajos incluido en el formato de SDK no significa que estas funciones sean completadas.

<a id="次に行う具体的な作業"></a>
### Las siguientes tareas concretas.

`prompts/START_CODEX.ja.txt` Prepara el M0 en el punto de partida y implementa la descarga, conservación y escritura de M1 5.4. No comience con la modificación de los nombres en formato o el desarrollo simultáneo de todos los idiomas.

<a id="次の作業記録の書式"></a>
## El siguiente registro de trabajo.

En cada trabajo se añaden las siguientes,`STATUS.json` A continuación, se actualizará la tabla de API.

- El día de trabajo y el objeto de la piedra de mil.
- Versión exacta de los estándares que se refiere.
- Los archivos modificados y el alcance implementado.
- Comando y resultados que se ejecutan (no se ejecutan)
- No existido, no controlado, y en el ámbito de la dependencia ambiental
- En el caso de que se trate de un ejemplo, y en el caso de que sea necesario, el mínimo.
- El mínimo que hay que hacer en la siguiente fase.

No te preocupes por agregar automaticamente las fechas o los resultados de éxito, sino por registrar el contenido real del trabajo.

[Ecualizador paramétrico sin conexión](../sdk/portable-dsp/README.md#parametric-eq-wav) · Se superaron tres pruebas en Windows x64. Los bloques de 37 y 512 fotogramas produjeron archivos idénticos byte a byte.

El fundido de EQ en C++ produjo 192 000 tramas estéreo idénticas con bloques de 37 y 512 en Windows x64. No se probó la reproducción física.

Los retardos estéreo y ping-pong superaron las pruebas de impulso y PCM16 en Windows x64. El error máximo fue de 0,75 unidades PCM16 en ambas versiones de seis segundos.

En Windows x64 se verificaron nueve combinaciones de tempo y figura en PCM. Trece órdenes inválidas no generaron WAV.

En Windows x64, dos versiones con eco de cinta difirieron del cálculo independiente en menos de una unidad PCM16. Sin señal procesada se conservaron las muestras originales.

Tres versiones del coro estéreo en Windows x64 coincidieron con una interpolación independiente con un error inferior a una unidad PCM16. En mono los acordes predeterminados bajaron 0,71 dB respecto al RMS estéreo.

En Windows x64, sin modulación ni realimentación, el flanger anuló 200 Hz y mantuvo la amplitud a 400 Hz. Con ambos signos de realimentación el error fue inferior a una unidad PCM16.

En Windows x64 se comprobó la respuesta fija a 1 kHz y cuatro versiones moduladas. El error RMS frente al cálculo independiente fue inferior a 0,37 unidades PCM16.

En Windows x64 se verificaron el trémolo y la panoramización predeterminados y con corchea con puntillo a 123,456 BPM. La profundidad cero conservó el PCM original.

En Windows x64 se estimaron caídas de 60 dB en 0,58 s y 1,75 s. Se verificaron retardo inicial, amortiguación, anchura y señal original.

En Windows x64 la placa alcanzó −60 dBFS en las 50 ventanas iniciales. Los WAV de sala y auditorio conservaron todos sus bytes.

Se superaron siete pruebas de distorsión y EQ en Windows x64. Las muestras de distorsión coincidieron con el RMS original dentro de 0,001 dB.

En Windows x64 todas las tramas PCM24 estéreo a 44,1 kHz con actualización a 8 kHz coincidieron con el cálculo. Los bloques de 37 y 512 produjeron archivos idénticos.

En Windows x64 el ecualizador dinámico redujo 8,33 dB el tono fuerte de 1 kHz y 0,02 dB el de 250 Hz. Pasaron las 19 pruebas WAV.

En Windows x64 se verificaron la reconstrucción sin compresión, la latencia y el enlace estéreo de tres bandas. Pasaron las 25 pruebas WAV.

La puerta y el expansor sin conexión de Portable DSP superaron 31 pruebas relacionadas en Windows. En gate_demo.py el RMS de las pausas bajó 44,24 y 6,27 dB respectivamente.

De-esser de Portable DSP superó 36 pruebas relacionadas en Windows. La prueba de dos tonos midió −7,07 dB a 6500 Hz y menos de 0,01 dB de cambio a 250 Hz.

Transient Shaper de Portable DSP superó 41 pruebas relacionadas en Windows. En dos versiones de batería, el RMS del ataque subió 4,69 dB y el de la cola bajó 6,47 dB respectivamente.

Ducker de Portable DSP mantuvo una reducción de 12 dB entre notas y recuperó la ganancia unitaria. Pasaron 46 pruebas relacionadas en Windows.

Stereo Imager de Portable DSP superó 52 pruebas relacionadas en Windows. La ganancia lateral fue de −46,15 dB a 60 Hz y +3,52 dB a 2 kHz.

Auto Pan para WAV superó 58 pruebas relacionadas en Windows. La salida a 120 BPM con cuatro negras por ciclo coincidió byte por byte con el ejemplo.

Auto Wah superó 63 pruebas relacionadas en Windows. Invertir el barrido intercambió las respuestas a 400 y 2400 Hz en la prueba de dos tonos.

Ring Modulator superó 69 pruebas relacionadas en Windows. La prueba de 1000 Hz × 250 Hz produjo bandas laterales de 750 y 1250 Hz con amplitud de pico de 0,25 cada una.

En Windows pasaron 12 pruebas de Python de análisis PCM, tono WAV y transposición. Se estimaron 440.108 Hz para un tono de 440 Hz. El siguiente paso es vincular los resultados al audio original antes de reutilizarlos.

Frequency Shifter superó 74 pruebas relacionadas en Windows. El desplazamiento de ±200 Hz conservó la separación de 600 Hz entre dos tonos.

Las 16 pruebas de Python pasaron en Windows. Al silenciar la ventana central del WAV se reutilizaron las dos vecinas y solo se recalculó la central. El resultado coincidió con el análisis sin caché.

Vocoder de 18 bandas superó 79 pruebas relacionadas en Windows. Al cambiar el control de 500 a 2000 Hz se invirtió el tono dominante de salida.

La prueba del espectro C++17 pasó en Windows. El error frente a la DFT directa fue inferior a 4e-12 en las 513 celdas. El ejemplo instalado dio cinco ventanas.

Granular Delay superó 85 pruebas relacionadas en Windows. El retardo fijo conservó todas las muestras PCM y la salida inversa coincidió byte por byte con el ejemplo.

Pasaron las dos pruebas de espectro en Windows. Añadir 750 Hz al ruido sintético elevó su banda de tres celdas en 46.6515 dB. A 3000 Hz el cambio fue cero con cuatro decimales.

Spectral Freeze superó 89 pruebas relacionadas en Windows. A los dos segundos, las amplitudes de 440 y 1230 Hz variaron menos de 0,00003 en la prueba de dos tonos.

Seis pruebas de transcripción WAV pasaron en Windows. El reconocedor japonés local ubicó dos frases sintéticas y no detectó texto en el silencio.

Spectral Delay superó 94 pruebas relacionadas en Windows, incluidas las de Spectral Freeze. Tres tonos simultáneos se separaron 150 ms.

En Windows pasaron 28 pruebas de Python y dos de espectro. Las repeticiones empezaron a 0.15 y 0.90 segundos. El acompañamiento continuo impidió asignar dos líneas.

Shimmer Reverb superó 99 pruebas relacionadas en Windows. Con una entrada de 400 Hz y envío de octava al 100 %, predominó la cola de 800 Hz.

Reverse Reverb superó 104 pruebas relacionadas en Windows. La respuesta al impulso terminó 1200 tramas antes del golpe original a 48 kHz.

Los ocho golpes sintéticos coincidieron con la cuadrícula de 5 ms. Un clic breve se mantuvo como ataque y se excluyó de la letra. Pasaron 23 pruebas de Python en dos ejecuciones en Windows.

Pasaron tres pruebas C++ en Windows. El ejemplo midió una correlación de 0.60. El promedio conservó 750 Hz y canceló 3000 Hz.

Pasaron cuatro pruebas C++ en Windows. Al cesar el tono Side de 3000 Hz, la primera ventana en silencio dio cero, un valor suavizado de 0.148304 y uno retenido de 0.176777.

En Windows pasaron cinco pruebas C++ y cuatro de WAV. Un tono mono de 997 Hz a plena escala dio −3.01026 LUFS. Un seno de 12 kHz a 45 grados dio −3.0103 dBFS de pico de muestra y +0.0447 dBTP tras interpolar.

En Windows pasaron cinco pruebas C++ y cuatro WAV. Las 312 lecturas absolutas de 60 archivos estéreo de EBU Loudness test set v05 © EBU cumplieron los límites evaluados de Tech 3341. Los errores absolutos máximos fueron 0,04645 LU y 0,29540 dB.

Las seis pruebas de Tech 3342 con EBU Loudness test set v05 © EBU cumplieron la tolerancia de ±1 LU. Los dos programas midieron 4,97822 y 15,01113 LU. En Windows pasaron cinco pruebas C++ y cuatro WAV.

La diferencia de sonoridad a corto plazo entre 44,1 y 48 kHz fue inferior a 0,004 LU en cuatro tonos. A 44,1 kHz el seno de 0 dBTP dio +0,0453 dBTP. En Windows pasaron cinco pruebas C++ y seis WAV. Las 40 comparaciones con el programa anterior a 48 kHz dieron JSON idéntico byte a byte.

En Windows pasaron cinco pruebas C++, nueve de WAV e informes y 40 comparaciones exactas a 48 kHz. A 44,1 kHz la diferencia absoluta con FFT 64× fue 0,005879 dB en la grabación CC0 y hasta 0,137762 dB en cinco pulsos.

Portable DSP 08254fd79 superó seis pruebas con la biblioteca C++ instalada en Windows. Ambos efectos sin conexión reprodujeron el mismo PCM en otro proceso. La diferencia con el ejemplo anterior fue de un paso PCM24 como máximo. Sin pruebas en anfitrión en tiempo real.

### 2026-12-20 · develop · Instrument DSP 0.25.0-rc.1

Base 968fe37a1. Recurrencia opcional en keys.hpp sin cambiar valores ni formato. Windows x64 MSVC, cinco frecuencias, 30 WAV iguales y diferencia cero en 12 pruebas de 32 voces. Ejemplos rápidos correctos.[Mediciones WASAPI](../sdk/instrument-dsp/FAST_SINE.ja.md) a 48 kHz y 480 muestras por canal, 32 voces: mediana 1568.05 → 636.25 µs, retrasos 8 → 3, dos colas vacías. Ocho voces: 1 → 4 retrasos. Sin pruebas de DAW u otros sistemas. Pendiente.

<a id="2026-12-20--develop--keys-0250-rc1-配布候補検証"></a>
### 2026-12-20 · develop · Pruebas de Keys 0.25.0-rc.1

Keys 0.25.0-rc.1 · 31 archivos, hashes y enlaces comprobados. Prueba limpia con MSVC x64 superada. Pendiente de aprobación.

Portable DSP 2026.12.20-rc.1 se publicó desde 641dae018 tras la aprobación. Se verificaron 350 entradas del ZIP público, siete pruebas en Windows y siete WAV. Coincidieron los planes y resultados anteriores de Hall en ambos sentidos.

Tras la aprobación se publicó Portable DSP 2026.12.20-rc.2 desde c225bfe59. Se verificaron las 353 entradas del ZIP. En Windows coincidieron 13 informes independientes y otros 24 límites de ventana. Con el ZIP público se superó el intervalo en 20 de 81920 llamadas.

Portable DSP 2026.12.20-rc.3 se publicó desde aeb999e4e tras la aprobación. Windows verificó el ZIP público, 18 pruebas C de reverberación y seis relacionadas. El medidor superó el intervalo en 56 de 81920 llamadas. Sin verificación en DAW.

El ejemplo audio-analysis/1 pasó ocho pruebas en Windows. Ocho ataques sintéticos dieron 120 BPM. La capa de cuatro guías aprobadas se reprodujo byte a byte. La primera nota editada se desvió 0,0192 cents y la reconstrucción HPSS tuvo un error RMS de 0,0000002413 FS. Se midieron ocho notas de voz sintética. Sin pruebas de voz real ni DAW.

Pasaron las 11 pruebas de audio-analysis en Windows. Las lecturas de 317 y 192000 fotogramas dieron resultados idénticos para 9 ataques a 120 BPM. El informe v1 a 48 kHz coincidió byte por byte. Faltan pruebas con grabaciones reales y DAW.

Pasaron 15 pruebas de audio-analysis en Windows. En cuatro pasajes de MusicNet coincidieron 91 de 257 ataques espectrales a 20 ms y 166 a 50 ms, con 52 detecciones adicionales a 50 ms. Las guías no cambian.

Pasaron ocho pruebas de ataques de audio-analysis en Windows. En dos nuevos pasajes de cuerda de MusicNet, adelantar 20 ms elevó las coincidencias a 20 ms de 19 a 34 sobre 121. De 60 pares originales, 40 mejoraron y 20 empeoraron.

Pasaron 12 pruebas de audio-analysis en Windows. En seis pasajes nuevos de MusicNet con 405 inicios, hubo 116 coincidencias a 20 ms sin ajuste, 147 con ajuste fijo y 137 con ajuste individual experimental.

Pasaron ocho pruebas de audio-analysis en Windows. En seis pasajes nuevos de MusicNet a 50 ms, la persistencia redujo detecciones adicionales de 89 a 70 y conservó los mismos 81 de 115 inicios suaves. Los aciertos bajaron de 326 a 314.

Pasaron ocho pruebas de audio-analysis en Windows. En otras cinco grabaciones de MusicNet se recuperaron 5 de 10 coincidencias perdidas a 50 ms, incluidos 2 de 6 inicios breves. Las detecciones adicionales subieron de 52 a 58.

Pasaron ocho pruebas de audio-analysis en Windows. En cuatro grabaciones distintas de MusicNet se conservaron 232 coincidencias a 50 ms, incluidas seis de nueve repeticiones. Las detecciones adicionales bajaron de 41 a 37 por una única toma de piano.

Pasaron 12 pruebas de audio-analysis en Windows. Las tres repeticiones omitidas solo tenían picos bajo el umbral a 50 ms. El ajuste no las recuperó. En otros cuatro pasajes de MusicNet se pasó de 7 a 8 de 12 repeticiones a 20 ms y se mantuvieron 9 a 50 ms.

Pasaron 16 pruebas de audio-analysis en Windows. En seis pasajes de MusicNet con 433 anotaciones, priorizar picos redujo las omisiones de 148 a 120 a 50 ms y aumentó las detecciones adicionales de 91 a 113.

Pasaron 12 pruebas de audio-analysis en Windows. En cuatro pasajes de MusicNet la fase elevó las repeticiones detectadas a 50 ms de 20 a 22 de 27. Las detecciones adicionales subieron de 43 a 59. A 20 ms se mantuvieron 11 repeticiones.

Pasaron ocho pruebas de audio-analysis en Windows. En cuatro pasajes de MusicNet se conservaron los 211 pares a 50 ms, con 16 de 19 repeticiones. La regla flexible redujo las detecciones adicionales de 72 a 66 frente al método de fase anterior. Sin añadir candidatos por fase hubo 49.

Pasaron 12 pruebas de audio-analysis en Windows. En seis tomas equilibradas de piano de MusicNet, la fase elevó las repeticiones a 50 ms de 12 a 13 de 24 solo por la toma 2307. Las detecciones adicionales subieron de 76 a 116. Las guías no cambian.

Pasaron nueve pruebas de audio-analysis en Windows. En seis pasajes distintos de MusicNet el filtro de nivel redujo las detecciones adicionales de 168 a 163 a 50 ms y perdió dos aciertos. De 59 candidatos adicionales de nivel estable sin coincidencia, 44 cayeron dentro de notas anotadas.

Pasaron nueve pruebas de audio-analysis en Windows. Exigir 3 dB de aumento en dos bandas conservó 0/75 candidatos de fase en seis tomas de piano de MusicNet y 1/23 en otras siete. El detector predeterminado no cambia.

Pasaron ocho pruebas de audio-analysis en Windows. En 13 tomas de piano de MusicNet se observó un aumento persistente de 12 dB en 350/688 aciertos base y 55/147 eventos sin coincidencia, pero en ninguno de los 98 candidatos de fase. La detección no cambia.

Pasaron cinco pruebas de audio-analysis en Windows. En 13 tomas de piano de MusicNet un aumento de 6 dB en el pico de flujo añadió un acierto a 50 ms y tres detecciones adicionales. Las repeticiones no mejoraron. Se mantienen los valores predeterminados.

Pasaron diez pruebas de audio-analysis en Windows. En 13 tomas de piano de MusicNet los ataques estimados elevaron los aciertos a 20 ms de 376 a 420. Retrasar 10 ms dio 437 pero empeoró 296 de 688 pares originales. Se mantienen los valores predeterminados.

Pasaron nueve pruebas de audio-analysis en Windows. En 13 pasajes distintos de piano de MusicNet un retraso de 10 ms elevó los aciertos a 20 ms de 403 a 466. A 50 ms se ganaron dos repeticiones y se perdieron dos. Se mantienen los valores predeterminados.

Portable DSP 2026.12.20-rc.5 se publicó desde 3c28cec63 tras la aprobación. En Windows x64 las 24 sumas coincidieron con rc.3. La mediana de ciclos del hilo durante el silencio tras un golpe bajó entre el 74 y el 81 por ciento en ocho casos. Persisten retrasos.

El anfitrión e5b88b43e de Portable DSP rc.5 verificó ganancia estéreo e historial en 497 paquetes silenciosos WASAPI a 48 kHz. El DSP cumplió los intervalos. La cola de 30 ms se vació tras 33,05 ms. El control forzado midió 134,36 ms. Se desconocen la causa y las pérdidas.

El anfitrión 4347b434c usó WASAPI en silencio a 48 kHz. Los 500 paquetes normales tuvieron cola positiva. Tras la pausa, la diferencia de reloj equivalió a 4798,552 fotogramas en la primera lectura al menos 200 ms después de reanudar. Cuatro pruebas pasaron. No se verificó la pérdida de audio.

El anfitrión e5b043871 mantuvo un eco estéreo de 6000 fotogramas al pausar la fuente tres veces. A 48 kHz coincidieron 240000 fotogramas y 494 lecturas. Se detectaron seis borrados de historial sin conexión. El dispositivo recibió silencio.

El anfitrión 0433b4d68 procesó 16800 fotogramas omitidos en tres saltos a 48 kHz. Coincidieron 240000 fotogramas estéreo y el historial. Dos vaciados adicionales no causaron saltos. Pasaron seis pruebas. WASAPI en silencio.

El ejemplo f765dce08 de Portable DSP rc.5 verificó seis ecos estéreo a 44,1 y 48 kHz. En WASAPI silencioso a 48 kHz tres pausas vaciaron la cola. Se recuperaron los picos al reprocesar 16800 cuadros. Pasaron siete pruebas. Sin garantía de continuidad audible.

Portable DSP rc.5, ejemplo 43d23aace, coincidió bit a bit a 44,1 y 48 kHz. A 48 kHz la mediana para cinco segundos de retardo bajó de 3395,9 a 818,5 µs. Pasaron ocho pruebas. WASAPI en silencio registró tres vaciados forzados y otro tras 36,05 ms.

El ejemplo 64509e1b6 de Portable DSP rc.5 procesó 30 s por capacidad a 48 kHz en WASAPI silencioso. Con 30 ms la cola se vació tras esperas de 52,89 y 35,93 ms. Con 60 ms no se vació, pero un servicio duró 12,20 ms. Diez pruebas superadas.

El ejemplo 53538717a de Portable DSP rc.5 alternó tres pares de 30 s en WASAPI silencioso a 48 kHz. Con 30 ms hubo 3, 1 y 11 colas vacías, con 60 ms ninguna. El DSP superó la duración del paquete una vez por ajuste. Doce pruebas superadas.

El ejemplo 205d8d357 de Portable DSP rc.5 midió tiempo y ciclos del hilo en WASAPI silencioso a 48 kHz. Con 60 ms dos paquetes de 480 cuadros tardaron 10,9478 y 13,9539 ms sin cambio del contador de tiempo de CPU. Incremento positivo mínimo de 15,625 ms. Catorce pruebas superadas.

El ejemplo 395bbb1e4 de Portable DSP rc.5 reprodujo dos secuencias de paquetes a 48 kHz sin conexión. Medianas del medidor de 336,6 y 340,2 millones de ciclos frente a 15,6 del retardo. Agrupar no redujo el tiempo de forma estable. Quince pruebas superadas.

El ejemplo 0b631908b de Portable DSP rc.5 midió 30 s de eco sin conexión. La entrada necesitó entre 33 y 37 veces los ciclos de la lectura en tres secuencias. Coincidieron los campos en vivo, la sonoridad integrada y el rango. Dieciséis pruebas superadas.

El ejemplo 884427fb8 de Portable DSP rc.5 verificó seis ecos alternos de 125 ms en ambos sentidos a 44,1 y 48 kHz. A 48 kHz las medianas para cuatro segundos de silencio y cola fueron 44,0 y 43,5 millones de ciclos. Diecisiete pruebas superadas.

El ejemplo 8639d6f9e de Portable DSP rc.5 verificó 48 saltos sin conexión a 44,1/48 kHz. Coincidieron audio e historial. Se detectaron el borrado del retardo y la rampa omitida. Dieciocho pruebas superadas.

El ejemplo 5df30934a de Portable DSP rc.5 conservó ecos durante ocho vueltas a 44,1/48 kHz. Coincidieron audio e historial en 16 casos. Python verificó 128 retornos. Diecinueve pruebas superadas.

El ejemplo accc1008b de Portable DSP rc.5 mantuvo rampas de ganancia entre vueltas. A 44,1 y 48 kHz coincidieron 420 posiciones automatizadas y 128 anteriores. Veinte pruebas superadas.

El ejemplo 5dc6e6886 de Portable DSP rc.5 interrumpió rampas a 0, 1 y 31 cuadros de la vuelta. Se verificaron 252 posiciones a 44,1/48 kHz con cálculo independiente. Veintiuna pruebas superadas.
