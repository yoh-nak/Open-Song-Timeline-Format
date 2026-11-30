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

<a id="54-audio-modelの検査範囲"></a>
## 5.4 Rango de prueba de los modelos de audio

Figura 5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 requiere un pino de toda la dependencia. También se aceptan los pinos de fuente adicionales que coinciden con los dijetos conocidos. § 9.1 Para el delta de AUDIO-PLAY-01 se verifica la respuesta de 1 a 1 de la gama y el canal de muestra indicado en el ensayo. Por ejemplo, la coincidencia de la colocación que divide una zona original en varias regiones de salida se informa como inadecuada. El mantenimiento y la transferencia de los trabajos originales son tratados como siempre, sin cambios en el esquema.

<a id="performance-visit全区間への拡張案"></a>
### Extensión de la Visita a toda la zona.

Indicar el objeto de prueba en un intervalo limitado de Visit y medio abierto, y dividirlo en un Tick en el que las opciones de inicio, fin y almacenamiento de la región cambian. En cada área se ajusta la gama de objetos y la elección del origen y la salida. Por ejemplo, si la región de salida se selecciona en Tick 240, no se aplicará la misma valoración de adecuación a ambos lados de la zona [0, 480]. Si no se puede determinar el punto de cambio, se conservará el examen y se devolverá el alcance que se puede comprobar. 5.4 AUDIO-PLAY-01 y el formato de almacenamiento se mantienen. Las pruebas 6.0 de ambos SDK incluyen también los puntos de cambio de la automatización de paso de la región participante en el límite. El número de zonas y las comparaciones fronterizas están limitadas por el llamador. El error de selección de la prueba de área incluye el intervalo medio abierto relativo a Visit, el Tick de puntuación en el momento de inicio, el Render y el ID del Plan de edición. La salida de un plan no resuelto puede mantenerse en un comp no seleccionado. La zona en la que se selecciona su salida no cumple con las condiciones de reproducción. No hay cambios en los datos hereditarios ni en los esquemas.

Diferenciar entre la selección de SaveComp y el movimiento de paso de la región habitual. De acuerdo con AUDIO-PLAY-01, si hay un tren mutante en la región de participación del Render de almacenamiento válido, se reportará la automatización participante-mute entre las zonas válidas. Por ejemplo, la zona de diagnóstico en la que la salida se desmarca con Tick 1 y se remuta con Tick 2 es [1, 2.]. Las zonas no seleccionadas continúan los exámenes. También se mantienen las reglas de herencia que rechazan la automatización a las regiones objeto de gestión.
