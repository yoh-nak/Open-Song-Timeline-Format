<a id="入力検査と変換の境界ostf-60-開発草案"></a>
# Límites de inspección y conversión en el borrador 6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/INSPECTION_AND_CONVERSION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/INSPECTION_AND_CONVERSION.md) [![Español](../../../../images/nav/lang-es.svg)](INSPECTION_AND_CONVERSION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/INSPECTION_AND_CONVERSION.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/INSPECTION_AND_CONVERSION.md)



<a id="d6-110--60採用"></a>
## D6-110 · 6.0 adopción

En la implementación que recibe un solo Score y OSTFP en una entrada SDK común, mantendrá el original y selecciona la versión objeto de procesamiento basada en la declaración de entrada. No es necesario crear aplicaciones o extensiones para elegir Core 5.4.0 y 6.0.0, Manifest 1.4.0 y 2.0.0. El alcance de los exámenes, los límites y las diagnósticas para las versiones individuales se aplican también cuando se especifique y se abre la versión.[Compartir API](../../sdk/API_REFERENCE.md)

5.4 de `docs/SDK_CONTRACT.md` 2 a 4 y 8 a 9 `docs/IMPLEMENTATION_PROFILES.md` § 3, 7 y 9 se distingue entre el origen y el valor de análisis, la capacidad y la base, la conversión y la pérdida. M1 permite identificar cuáles han sido los resultados recibidos, desde los clientes que solo muestran el nombre de la canción hasta Validator/Converter/DAW que utiliza el mismo SDK.

| Tratamiento | Significado del resultado. |
|---|---|
| Exámenes de entrada | devolver el valor y el origen que se ha leído. Se muestra el alcance de la información de la canción de Core, la estructura física de ZIP, según el objeto de prueba. Diferenciar los límites de entrada, la incorrección estructural y las formas no respaldadas por diagnóstico. |
| Validator | La estructura y el sentido de la prueba están completados. La verificación del paquete se encarga de ZIP físico, Manifest y los miembros reales de la respuesta, dijetos y referencias interdocumentales. Si no se examina la etapa necesaria, se conservará la decisión de conformidad. |
| Conservación original. | Devolver la línea de trabajo completa original. El hash y la longitud corresponden a la línea de trabajo original. |
| Converter | La forma y la versión de las entradas y fuentes, la dirección de conversión, los elementos expresados y el mantenimiento y la pérdida similares, intransparentes. Convertir la nueva potencia de trabajo que realmente se ha convertido. |

5.4 La estructura, el significado obligatorio y las reglas de transición se mantienen. Los cambios en el esquema de esta regla, los identificadores de formato de 6.0 y la adición de los informes de pérdidas nativas son actualmente cero. La conversión futura define las reglas de la dirección del objeto individualmente y se reutilizará si se puede aplicar el informe estándar de Interchange o Lite 5.4.

Los estándares `examples/02-expanded-song.ostf` En el caso de que se trate de Core 5.4.0, el nombre de la canción y el PPQ.`original` Conservarlo en otro archivo. La fuente de M1 realizó este recorrido y el examen de los header locales de la OSTFP en ambos idiomas. Los límites de la prueba se especifican en la API SDK. Este punto es el primer ejemplo de M1. Los resultados del examen actual son[Progreso de desarrollo](../../docs/PROGRESS.md)y en el registro.

[SDK API](../../sdk/API_REFERENCE.md) · [Compatibilidad y transición.](COMPATIBILITY_AND_MIGRATION.md)

<a id="musicxml冒頭テンポの読み取り案"></a>
## Extracción preliminar del tempo inicial de MusicXML

Antes de importar el tempo inicial, extrae la unidad escrita y los puntillos, los BPM en negras, el valor explícito de reproducción, el seleccionado y su origen. Si una negra con puntillo = 90 y `sound tempo="108"` coinciden al inicio, conserva la indicación y reproduce a 108 BPM. Sin valor explícito, propone 135 BPM. Diagnostica cambios posteriores, instrucciones múltiples, restricciones por pasada y otras notaciones no admitidas.

La herramienta Python comprueba la distinción entre notación y reproducción de §6 de MusicXML Mapping 5.4. La escritura de Core, conversión general y conservación del original en un proyecto se tratan aparte. El llamador conserva el MusicXML original. La prueba no cambia especificación ni esquema. [Entradas, diagnósticos y ejemplos](../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

El ejemplo Core preparado guarda 108.125 BPM en el tick 0 de `timeline.tempoChanges[0]` y negra con puntillo = 90 en `notation.marks[0].tempo`. El anclaje señala el comienzo del compás. La vista previa coteja el tick 0 y el compás indicado para distinguir reutilización, inserción y conflicto. La preparación verifica los dos hashes y las condiciones y conserva los bytes JSON ajenos. Si se reutiliza todo, devuelve los bytes Core originales. Sobrescribir el origen es otro paso. [Preparación y diagnósticos](../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

En el guardado condicional el host verifica la revisión de la propuesta y los bytes Core. SQLite coteja la revisión persistida antes de sustituirla. Tras recargar, se prepara desde el Core nuevo. Una propuesta antigua sigue obsoleta aunque Undo restaure bytes idénticos. Ambos hosts comparan revisiones, SHA-256 guardados y los dos valores de tempo. [Conflicto, Undo y Redo](../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

El prototipo OSTFP admite Core incluido, recursos locales y Production Session con ruteo estático. Actualiza el SHA-256 de Core en Manifest y Production y el de Production en su declaración. Conserva los recursos y vínculos. Puesto que el tempo afecta a la reproducción, automatización, posición de grabaciones, renders y sesiones requieren revisión; actualizar hashes no basta. Un Core con ID de documento y revisión también exige tratar las revisiones y acompañantes por separado. El ejemplo sigue la distinción de §26 de 5.4 entre revisión de partitura y revinculación sin cambiar formatos ni esquemas adoptados. [Preparación y revinculación de OSTFP](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

El guardado condicional rechaza un ZIP de propuesta antiguo aunque coincida el SHA-256 de Core interno. Ambos hosts reproducen un conflicto con el título de Manifest y comprueban el guardado tras recarga, los ZIP exactos en Undo y Redo, vínculos WAV, ruteo y hashes. [Guardar y restaurar OSTFP](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

El ejemplo `native` de Production Session 5.4 conserva el tick inicial y los fotogramas seleccionados. De 120 a 108.125 BPM, el tick 480 pasa de 1/2 a 96/173 s. Ambos leen desde el fotograma 2000 y conservan los bytes. Con el tempo más lento la ventana termina antes que la región. El prototipo exige revisar Production. [Tiempo de la región](../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

Al inspeccionar los fotogramas de un Visit nativo y el recorte de Comp, el SDK integra los BPM decimales originales como fracciones exactas. Con 480 PPQ, 120.1 BPM y 9608 Hz, cada tick avanza diez fotogramas exactos. El agotamiento de la ventana sigue las reglas heredadas.

Antes de aplicar un cambio de tempo a una grabación, compara segundos, límite de fotograma y cola silenciosa con los mismos anclajes. El prototipo cubre ruteo estático, una región nativa sin fundidos y un PCM WAVE resoluble. Los tempos posteriores se conservan. La aplicación exige aceptar los efectos informados. La revisión es de solo lectura e identifica por hash OSTFP, Core, MusicXML y WAV. Revincular múltiples regiones o un Comp se trata aparte. [Comparación previa](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

La aceptación conserva `reviewSha256` y los cuatro SHA-256 de entrada. El verificador recalcula con los mismos archivos y coteja la identidad completa, con segundos y fotogramas. Cambiar solo Manifest o volver a serializar MusicXML invalida el registro. El host gestiona identidad y autorización. Preparar y guardar OSTFP son pasos separados. [Crear y verificar aceptación](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

La preparación verifica la aceptación y actualiza solo el tempo inicial y los hashes requeridos. Conserva WAV, ticks, fotogramas, tempos posteriores y marca impresa. Reabre el ZIP y coteja segundos y silencio aceptados. Si no cambia nada, devuelve el ZIP original. [Preparar OSTFP con el tempo aceptado](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)

Incluso un cambio solo en Manifest invalida la aceptación. Revisa el ZIP nuevo y guarda un candidato recién aceptado. Undo restaura el ZIP exacto de la otra escritura y las posiciones previas. Redo restaura el ZIP importado y las posiciones aceptadas. [Guardado condicional y restauración](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

La revisión de solo lectura compara varias grabaciones nativas por canal. Si una grabación queda tras el tramo modificado, puede cambiar de posición en segundos conservando duración y fotogramas de origen. La aceptación vincula la comparación y hashes WAV en orden de informe. Se reabre el OSTFP para cotejar canal, fotogramas, WAV y posición de todas las regiones. [Preparar varias grabaciones](../../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

Los hosts Python y JavaScript guardan por separado a partir del mismo ZIP y candidato. JavaScript deriva los segundos y el silencio de los fotogramas del Visit nativo y los coteja con la revisión aceptada. También comparan las identidades de los ZIP y leen los recibos SQLite del otro host.

<a id="54-audio-modelの検査範囲"></a>
## 5.4 Rango de prueba de los modelos de audio

Figura 5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 requiere un pino de toda la dependencia. También se aceptan los pinos de fuente adicionales que coinciden con los dijetos conocidos. § 9.1 Para el delta de AUDIO-PLAY-01 se verifica la respuesta de 1 a 1 de la gama y el canal de muestra indicado en el ensayo. Por ejemplo, la coincidencia de la colocación que divide una zona original en varias regiones de salida se informa como inadecuada. El mantenimiento y la transferencia de los trabajos originales son tratados como siempre, sin cambios en el esquema.

<a id="performance-visit全区間への拡張案"></a>
### Extensión de la Visita a toda la zona.

Indicar el objeto de prueba en un intervalo limitado de Visit y medio abierto, y dividirlo en un Tick en el que las opciones de inicio, fin y almacenamiento de la región cambian. En cada área se ajusta la gama de objetos y la elección del origen y la salida. Por ejemplo, si la región de salida se selecciona en Tick 240, no se aplicará la misma valoración de adecuación a ambos lados de la zona [0, 480]. Si no se puede determinar el punto de cambio, se conservará el examen y se devolverá el alcance que se puede comprobar. 5.4 AUDIO-PLAY-01 y el formato de almacenamiento se mantienen. Las pruebas 6.0 de ambos SDK incluyen también los puntos de cambio de la automatización de paso de la región participante en el límite. El número de zonas y las comparaciones fronterizas están limitadas por el llamador. El error de selección de la prueba de área incluye el intervalo medio abierto relativo a Visit, el Tick de puntuación en el momento de inicio, el Render y el ID del Plan de edición. La salida de un plan no resuelto puede mantenerse en un comp no seleccionado. La zona en la que se selecciona su salida no cumple con las condiciones de reproducción. No hay cambios en los datos hereditarios ni en los esquemas.

Diferenciar entre la selección de SaveComp y el movimiento de paso de la región habitual. De acuerdo con AUDIO-PLAY-01, si hay un tren mutante en la región de participación del Render de almacenamiento válido, se reportará la automatización participante-mute entre las zonas válidas. Por ejemplo, la zona de diagnóstico en la que la salida se desmarca con Tick 1 y se remuta con Tick 2 es [1, 2.]. Las zonas no seleccionadas continúan los exámenes. También se mantienen las reglas de herencia que rechazan la automatización a las regiones objeto de gestión.
