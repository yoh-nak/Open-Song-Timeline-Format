<a id="score-recognition--experimental-json-interface-01"></a>
# Reconocimiento de partituras · Interfaz JSON experimental 0.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/score-recognition/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/score-recognition/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/score-recognition/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/score-recognition/README.md)


[Dos lectores de PDF y pruebas](../../examples/sdk/score-recognition/README.md)

El host revisa una página monofónica y prepara Core 6.0.0. La CLI Python no carga motores ni necesita un lector PDF. Entrega al motor el PDF y la solicitud por separado. Conserva original, resultado, correcciones y aprobación fuera de Core. No cambia la API instalada.

<a id="wire-contract"></a>
## Contrato de intercambio

Ejecuta Python con [bridge.py](../../../../../sdk/score-recognition/bridge.py) con los argumentos indicados. Tras BARS cada archivo es JSON UTF-8 sin claves duplicadas, máximo 256 KiB. Campos obligatorios y cerrados. Una respuesta en stdout. Descarta la salida si el código no es cero.

* `request PDF BARS` emite la solicitud siguiente. PDF empieza por %PDF- y no supera 16 MiB. BARS indica 1–16 compases completos confirmados de la primera página. El puente verifica cabecera e identidad y el motor valida página y diseño. No redondear subdivisiones.
* `validate PDF BARS RESULT` verifica solicitud, procedencia y celdas. Devuelve ID pendientes en orden. Una estructura válida puede tener pulsos sin leer.
* `preview PDF BARS RESULT FIXES` recalcula tono y tiempo y devuelve celdas, eventos, cambios, motor, hashes de solicitud, resultado y candidato, tempo y omisiones. Las dudas bloquean la vista previa.
* `stage PDF BARS RESULT FIXES APPROVAL` exige la vista revisada tras confirmación explícita y vuelve a calcularla. Verifica vigencia, no identidad del usuario. El cliente controla la adopción.

Solicitud para study.pdf

~~~json
{"profile":"ostf.score-recognition/0.1","sha256":"641e79130e4f36b87b089dad0a812810b87df83b9c2b251a77ef6e353acab8c7","page":1,"bars":2}
~~~

RESULT contiene request idéntico, engine y version (1–96 caracteres ASCII alfanuméricos o . _ : -) y cells. Una celda por negra en 4/4 en orden m1b1 a m1b4, m2b1 y siguientes. Se rechazan omisiones, duplicados, desorden o pulsos extra. El ID fija inicio y duración.

~~~json
{"id":"m1b1","page":1,"box":[0.159375,0.15,0.21875,0.75],"confidence":1,"choices":[{"kind":"note","step":"F","octave":4,"accidental":"sharp"}]}
~~~

* box indica izquierda, arriba, derecha y abajo en [0,1] desde la esquina superior izquierda tras girar la página. Ancho y alto positivos incluso sin lectura. confidence es finito en [0,1] y no aprueba automáticamente.
* choices admite de 0 a 8 hipótesis distintas. Cero indica falta de lectura, varias indican duda y una es propuesta. Silencio {"kind":"rest"}. Notas A–G, octava 0–8, accidental none, sharp, flat o natural. Sin armadura ni transposición. La alteración rige en la misma nota y octava hasta otra señal o compás, incluso tras silencios.
* FIXES asocia ID existentes a eventos completos. Usa {} si no hay cambios. El revisor puede aportar otra interpretación. Ejemplo con un fa omitido y un sostenido dudoso.

~~~json
{"m1b4":{"kind":"note","step":"F","octave":4,"accidental":"none"},"m1b1":{"kind":"note","step":"F","octave":4,"accidental":"sharp"}}
~~~

PPQ 480 y 120 BPM por defecto. El ID de nota corresponde a la celda. Los silencios avanzan sin ataque. El informe conserva escritura y silencios. Core omite diseño, pruebas y Notation. No se edita el original. Otros ritmos, anacrusas, polifonía, repeticiones y más páginas requieren otro perfil.

<a id="located-review-02"></a>
## Local review 0.2

[Source-tree CLI](../../../../../sdk/score-recognition/review.py) · [Entradas reproducibles](../../examples/sdk/score-recognition/README.md#review-02)

Un hermano opt-in de 0.1. Los clientes existentes mantienen el puente.py. Use review.py cuando un host debe mostrar símbolos inciertos antes de adoptar un candidato Core. No hay exportación de paquetes, SDK ABI o cambios de esquema de puntuación. Esta herramienta depende de la salida y el SDK Python existente.

~~~text
python review.py request SOURCE TYPE BARS
python review.py inspect SOURCE TYPE BARS RESULT
python review.py correct SOURCE TYPE BARS RESULT FIXES
python review.py stage SOURCE TYPE BARS RESULT FIXES APPROVAL
~~~

TYPE es electronic-pdf, scan-pdf o scan-png. Declarar la procedencia explícitamente. A PDF cabeza sola no puede distinguir los escaneos. La solicitud se une sourceType, original SHA-256, página 1, barras y perfil ostf.score-recognition/0.2. El mismo archivo con un tipo diferente invalida la revisión. El motor debe decodificar la fuente. El mismo tamaño y JSON límites 0.1.

RESULT hace eco de la solicitud y lleva motor, versión y células como en 0.1, más un objeto de marcas. Cada marca obligatoria tiene página, caja, confianza y opciones con las mismas coordenadas y rangos que las células. Uso [] para desconocido, nunca omitir una medida o voz no localizada. Dar el mejor área de búsqueda disponible, hasta toda la página. Proporcione cuatro puestos celulares por medida sin resolver. Los datos de alambre malformado se rechazan por separado del diagnóstico musical. Las opciones estructurales son distintas fichas ASCII no vacías de la mayoría de 48 caracteres, hasta ocho. Por ejemplo, el medidor puede tener ["3/4","4/4"]. La siguiente tabla especifica todos los valores representables por este convertidor.

| Obligatorio ID | Interpretación apoyada |
|---|---|
| diseño | Sistema único |
| medidor | 4/4 |
| clave | 0 (sin firma, accidentales escritos todavía se aplican) |
| mN.measure | completo |
| mN.voice | single |
| mN.beam | ninguno |
| mN.repeat | ninguno |

N comienza a la 1. Estas marcas describen un sistema, un medidor constante y una llave, y propiedades por medida. Report changes, partial measures, extra voices, rayos and repeats explicitly as unsupported values or unresolved alternatives. Nunca los descartes para obtener la salida.

inspeccionar y corregir la lista de artículos completos con opciones originales, confianza en el motor, valor efectivo, corregido y necesidadesRevisión de banderas. Para cada diagnóstico de problemas de bloqueo da id, categoría, código, página, caja y valor soportado. Los IDs se refieren a la fuente original. El orden es el diseño, medidor, clave, medida/voz/beam/repeat por barra, luego los latidos escritos. Las opciones vacías no dan lectura, alternativas ambiguas, y una sola propuesta por debajo de 0.8 de baja confianza. Un único valor sin soporte tiene precedencia incluso después de la edición. Este umbral es una política de revisión para el perfil de previsualización, no una estimación de precisión calibrada.

FIXES es {"resultSha256": "<raw RESULT SHA-256>","edits":{"meter":"4/4","m2.voice":"single"}}. Presentar el conjunto completo de edición acumulativa cada vez. Un host puede confirmar explícitamente un valor de baja confianza. Beat edits utilizan el objeto de evento completo 0.1. Nunca suministre una señal de apoyo a menos que la fuente lo justifique. Una interpretación sin resolver da canStage=false y candidate=null incluso cuando el comando tiene éxito. De lo contrario, el candidato incluye garrapatas efectivas, tono, omisiones y la digestión propuesta. Presentar toda la respuesta para la aprobación. etapas comprueba que la respuesta exacta de nuevo y escribe sólo los bytes Core. La aprobación es el consentimiento local de los anfitriones, no una firma. Las mismas limitaciones de salida que 0.1 se aplican.

<a id="eighth-pairs-03"></a>
## Octavo pares 0.3

Opt in with `review.py --eighth-pairs` antes de cada operación. El valor predeterminado sigue siendo 0.2. Regenerar la solicitud, resultado del motor, soluciones y aprobación juntos. Versión 0.3 utiliza el perfil `ostf.score-recognition/0.3` y los mismos relojes, la identidad fuente y las reglas de validación. [Ejemplo medido](../../examples/sdk/score-recognition/README.md#eighth-notes).

Una celda de 25 centavos puede representar un solo par de vigas. Utilice esta misma forma de elección al corregir todo el ritmo.

~~~json
{"kind":"eighthPair","notes":[{"kind":"note","step":"F","octave":4,"accidental":"none"},{"kind":"note","step":"G","octave":4,"accidental":"none"}]}
~~~

Exactamente dos eventos lanzados en el orden escrito comparten la caja de ritmo y confianza. El valor correspondiente de mN.beam debe ser par-b1, par-b2, par-b3 o par-b4 para ese ritmo. Use ninguno si no ocurre ningún par. A la mayoría de un par por bar. Un desajuste o bloques adicionales de par se estancan con rayo.rhythm-conflict una vez que los golpes afectados y el rayo resuelven. Arreglar ambos campos juntos cuando se reagrupen. Mantén los golpes sin leer vacíos. No hay grupos nidos ni descansa dentro del par.

Para beat m1b2 las filas candidatas tienen IDs m1b2,.1 y m1b2.2, sourceId m1b2) y duraciónTick 240 en PPQ 480. Aplique accidentales en orden. Las notas Core conservan el momento y el lanzamiento. Mantenga la revisión para grabado de vigas, ortografía escrita y procedencia de imagen. No se agrega ninguna notificación o exportación estable de SDK.

<a id="long-rests-04"></a>
## Descanso largo 0.4

Para un descanso medio alineado o una barra completa de silencio en 4/4, pase --respaldo largo antes de la operación para revisar.py. Usa la misma bandera en replay.py. Esto selecciona ostf.score-recognition/0.4 incluyendo octavos pares. Defaults y --ocho-pairs no se cambian. Recrear la solicitud, resultado, correcciones y aprobación al cambiar los perfiles. [Entrada y cheques](../../examples/sdk/score-recognition/README.md#long-rests).

Para elegir o corregir un silencio de blanca en el tercer pulso se usa {"kind":"longRest","value":"half","startBeat":3}. Repeat it in both covered cells. A half starts at beat 1 or 3. A whole starts at beat 1 and repeats {"kind":"longRest","value":"whole","startBeat":1} in all four cells. Beat numbers are one-based within the measure. Use the same source box for cells referring to the same glyph. Never infer these choices from empty cells.

El host revisa todos los IDs cubiertos. Un conflicto de valores resueltos produce evento.rest-conflicto a su ritmo. Las opciones no resueltas mantienen su diagnóstico original. Los ritmos de inicio inválidos, tipos y formas son rechazados. Para dividir un todo en mitades reemplazan las cuatro células y aprueban la nueva revisión, incluso si los bytes Core siguen siendo idénticos. Las filas avanzan un cuarto cada una. Core almacena el tiempo silencioso y la duración de la pista. Mantenga la revisión para recuperar la agrupación de reposo escrito. No hay nuevos campos o exportaciones de paquetes básicos.

<a id="mixed-eighths-05"></a>
## Ocho mezclados 0.5

Use --mixed-octaveces antes de cada replay.py o review.py operación para ostf.score-recognition/0.5. Este perfil incluye 0.4 y añade un latido mixto. Las solicitudes más antiguas conservan su forma. Regenerar la solicitud, observaciones, correcciones y aprobación al cambiar los perfiles.

~~~json
{"kind":"mixedEighths","notes":[{"kind":"rest"},{"kind":"note","step":"F","octave":4,"accidental":"none"}]}
~~~

Una opción o corrección completa del latido debe contener exactamente una nota y un descanso en orden escrito. La marca de haz no debe asignar un par de vigas a ese ritmo. Ambas mitades comparten la caja fuente y la confianza. Las dos filas candidatas llevan el sourceId y la duraciónTick 240 en PPQ 480. La nota Core sonora mantiene el sufijo .1 o .2 de su ranura real. Sólo notas actualizan el estado accidental. Revertir el orden cambia el ataque por 240 garrapatas e invalida la revisión anterior. Mantenga el informe para descansos escritos y ortografía. [Example](../../examples/sdk/score-recognition/README.md#mixed-eighths).

Para [octavos conflictivos](../../examples/sdk/score-recognition/README.md#mixed-eighth-conflicts), staff-grid 0.18 devuelve una lista de opciones de beats vacía y confianza 0. La caja de voz cubre los golpes conflictivos en esa medida. Cada latido mantiene su propia caja incluso después de que se corrija un latido adyacente. La caja de medida permanece separada. En el [estudio de barlina](../../examples/sdk/score-recognition/README.md#barline-review), la caja batida mixta termina en la línea de barras detectada y la evidencia de voz permanece en su propia medida. Un tallo o bandera perdidos en las hojas de la primera final de la prueba de reposo que golpeó sin leer mientras preserva el siguiente latido. El [estudio de posición y posición](../../examples/sdk/score-recognition/README.md#final-beat-pitch-and-position) mantiene los mismos campos JSON cuando el primer símbolo cambia. Una edición de eventos solo deja `voice.unread` y `measure.unread` bloqueo hasta que se resuelvan esas marcas. El 0.5 El formato de alambre no cambia. Recomputa las correcciones contra el nuevo resultado digest.
