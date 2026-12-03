<a id="track-freeze-and-unfreeze"></a>
# Track congelar y no congelar

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/TRACK_FREEZE_DRAFT.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/TRACK_FREEZE_DRAFT.md) [![Español](../../../../images/nav/lang-es.svg)](TRACK_FREEZE_DRAFT.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/TRACK_FREEZE_DRAFT.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/TRACK_FREEZE_DRAFT.md)



**Especificaciones de desarrollo.** Este contrato es para una futura revisión de la Sesión de Producción. La publicación que adopta asigna la versión del perfil, el esquema URI y la vinculación de OSTFP. Utilice las versiones publicadas existentes para proyectos que no requieren este contrato.

<a id="what-a-frozen-track-plays"></a>
## ¿Qué juega una pista congelada?

Producción Sesión Propiedad `trackFreezes`, una serie opcional de registros de congelamiento encabezados por `channels[].id`. Un registro ausente significa **vivo**. Un registro actual significa **congelado**, incluso si la reproducción del rendimiento salvado no está disponible. El registro reemplaza el señal que entra en el mixer del canal con un PCM renderizado. Deja los clips originales, notas, cadena de dispositivos y fuentes de audio disponibles para desfrío. Deja traces ganancias, pan, mute, solo, envíos y autobuses de baja corriente bajo los mismos controles de mixer.

Antes de congelar, la fuente y la cadena de dispositivos ordenados alimentan al mezclador. Después de congelar, el activo verificado alimenta el mismo punto. Tanto los envios pre-pater como post-pater toman el señal de sustitución a través de sus tapas existentes. El anfitrión no debe mezclar la fuente en vivo con el rendimiento ni ejecutar de nuevo la cadena de dispositivos perpasados en el rendimiento.

```mermaid
flowchart LR
  original["Core tracks / Production audioRegions"] --> devices["Production deviceIds"]
  devices --> live["live"]
  record["Production trackFreezes"] --> asset["Manifest → PCM audioSource"]
  asset --> frozen["frozen"]
  live --> mode{"Choose one source"}
  frozen --> mode
  mode --> mixer["Channel mixer"]
  mixer --> routes["Sends → bus / master"]
```

<a id="saved-json"></a>
## Salvación JSON

El [El proyecto de JSON Schema fragment](../../../../../spec/6.0/track-freezes.draft-1.schema.json) Valida el valor de `trackFreezes`. Las identidades de archivos cruzados, el timing y la ruta requieren los controles semánticos a continuación.

```json
{
  "trackFreezes": [
    {
      "channelId": "lead",
      "renderAssetId": "lead-freeze",
      "endTick": 3840,
      "scoreSha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
      "inputProjectSha256": "fedcba9876543210fedcba9876543210fedcba9876543210fedcba9876543210"
    }
  ]
}
```

| Field | Contract |
|---|---|
| `channelId` | Resolución de una vez a una existente `track` o `audioTrack` Canales de producción. Al menos un registro por canal. |
| `renderAssetId` | Resolución a través de producción `assets[]` y el existente OSTFP Manifiesto vinculante a un embajado `audioSource` Los activos de PCM. Verifique sus bajos exactos, la tasa de muestra declarada, el número de canales y el número de cuadros. El número de canales debe corresponder al canal de mezcla del objetivo. |
| `endTick` | Punto final exclusivo del intervalo renderado `[0, endTick)` en el TIC de la fuente. Los cuadros seleccionados comienzan en el cuadro cero y utilizan el mapa de ritmo salvado a la tasa nativa. Almacenar exactamente el techo de los segundos elapsados multiplicado por la tasa de muestra en los cuadros, calculado con la aritmética del ritmo exacto adoptado. El renderer incluye cualquier cola requerida dentro del intervalo declarado. El cambio es silencioso más allá de ese intervalo. |
| `scoreSha256` | SHA-256 de los bajos de puntuación exactos utilizados para render. Tiene que coincidir con la vinculación de puntuación activa y de puntuación de Production para utilizar el rendimiento. |
| `inputProjectSha256` | SHA-256 del ZIP OSTFP exacto usado en el renderizado. En un nuevo renderizado se usa el ZIP congelado antes de sustituirlo. El hash registra el origen y permite comprobar la revisión antes de guardar. |

<a id="freeze-reopen-and-unfreeze"></a>
## Frío, reabierto y no congelado

1. **congelado .** Seleccione un canal en vivo. Realizar una revisión consistente del proyecto de fuente. Resuelve sus notas originales o audio, instrumento o fuente, efectos de inserción ordenados, estados de dispositivo y automatización de flujo superior. Render inmediatamente después de esa cadena y antes de los controles del mixer de pista. Incluye un intervalo final completo que cubra todos los materiales de fuente aplicables y la cola declarada. El primer proyecto cubre la reproducción lineal salvada de un canal con entradas autónomas. Proyectos que requieren visitas alternativas o entrada en vivo, cadenas laterales transcanales que involucran el objetivo, o una dependencia de ascenso no resolvida están fuera de esta primera operación.
2. **Compromiso →** Comparar el ZIP SHA-256 con `inputProjectSha256` inmediatamente antes de la comisión. Establecer el activo, las entradas Manifest y el registro de producción juntos. Las entradas y ediciones de la pista existentes deben permanecer intactas. En caso de una revisión incorrecta o de validación fallida, dejar la revisión anterior del proyecto intactos. Los artefactos de un trabajo fallido no son una congelación.
3. **Reapertura y Editar.** Utilice el rendimiento salvado sólo después de la validación del canal, Score binding, Manifest y los medios resueltos. Un autor de apoyo debe rechazar los cambios en las entradas de render mientras se congelan, o atómicamente se desfrenan o se retiren los canales afectados como parte de la edición. Las entradas incluyen la línea de tiempo de fuente, las rutas y regiones seleccionadas, la automatización de flujo superior, los instrumentos, las entradas y los activos de dependencia. Los cambios en el flujo inferior de la mezcla pueden ser guardados mientras se congelan. Si un vinculo es estale, el rendimiento está ausente o la propiedad es ambigua, mantenga el estado salvado y informe por qué el reproductor no está disponible. Un solo plug-in que se pierde no impide la reproducción de un rendimiento salvado verificado. Los registros de entrada ZIP se digestan provenientes y por sí mismos no pueden verificar las ediciones de producción de un escritor externo.
4. **No se congelan.** Después de comprobar la revisión actual del proyecto y confirmar que la pista original y sus entradas salvas pueden ser reactivadas, eliminar el registro del canal y restaurar la evaluación de la fuente original y la cadena de dispositivos en un solo comité. Preserva todos los controles actuales de mixer. Esta operación no requiere que el activo rendido sea jugable. Si las condiciones previas actuales impiden la reactivación, reportarlas y dejar intactos el estado salvado. Mantener reutilizables rendir activos por defecto. Una eliminación separada sólo puede eliminar un activo después de comprobar todas las referencias restantes, incluido el historial o los vínculos compartidos, cuando se aplique.

Tratar congelado y no congelado como un paso cada uno. Un refrigerador ya vivo no produce ninguna edición, y un refrigerador ya congelado requiere una operación de refrigeración explícita. Con varios canales congelados, valida las referencias afectadas y comete cada cambio de vinculación atómicamente. Los anfitriones exponen inspección de estado, congelamiento, desfriado y reproducción de rendimiento salvado como capacidades separadas.

<a id="compatibility-and-implementation-status"></a>
## Compatibilidad y estado de implementación

Los esquemas de la Sesión de Producción Core, Lite y Publicado están inalterados. Este campo requiere la futura revisión de Producción para que un lector pueda diagnosticar reproducciones no apoyadas en lugar de jugar silenciosamente la fuente. Una exportación de compatibilidad puede expresamente render o flamenciar el resultado audible y reportar la pérdida de edición reversible, o expresamente no congelar antes de exportar y reportar el cambio en la reproducción. Mantenga el proyecto original en ambas rutas.

Los SDK de desarrollo verifican el PCM WAVE y pueden preparar un OSTFP borrador a partir del WAV del anfitrión. También preparan la eliminación de un registro de congelación y conservan los WAV, los ajustes actuales del mezclador y las demás pistas congeladas. El anfitrión se encarga de renderizar, reproducir y guardar de forma condicional. [Ejemplo de descongelación](../../../../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

Los anfitriones de referencia de Node.js y Python guardan y abren de nuevo el OSTFP mediante SQLite, conservan el proyecto que gana un conflicto y restauran el ZIP anterior al deshacer. Un caso de una sola región comprueba qué WAV suministra la muestra antes del fader. [Ejemplo de anfitrión](../../../../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

Un host de referencia MIDI compara 360 000 fotogramas PCM de un instrumento y un inserto de prueba con el WAV congelado. Al bajar el fader durante la congelación, baja el envío posfader y el envío prefader conserva su nivel. Al descongelar se recuperan el instrumento y el inserto con el nuevo nivel del fader. Ambos SDK exponen la toma guardada de cada envío. Quedan pendientes las pruebas de reproducción en un DAW con complementos reales. [Flujo de señal y mediciones](../../../../../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

El verificador MIDI compara seis capturas OSTFP y 24 archivos WAV para comprobar el estado guardado y el flujo de señal. Las pruebas automáticas usan capturas sintéticas. El adaptador aporta las exportaciones reales del mezclador y del proyecto del DAW. El verificador también admite una región de audio nativa. Resuelve el WAV original y usa el desplazamiento de origen y su posición en la línea de tiempo para comprobar la señal capturada y el WAV congelado. [Procedimiento de captura y verificación](../../../../../examples/sdk/track-freeze/README.md#check-a-daw-capture)

Antes de preparar la congelación o descongelación, el SDK verifica que la ventana de fotogramas de la región de audio original quepa en el recurso vinculado y que sus fundidos quepan en la región. Con fuentes WAVE PCM entero compatibles, el SDK también compara la cantidad real de fotogramas, la frecuencia de muestreo y los canales con la declaración.

Para un dispositivo Portable DSP activo en el estado guardado, se comprueban el grafo y los enlaces de recursos. El candidato conserva el grafo y los recursos y actualiza las referencias SHA-256 de Production y del manifiesto.

La comprobación combina los indicadores guardados con la automatización de activación y bypass. Examina el intervalo renderizado al congelar y la línea de tiempo en vivo al descongelar. Los puntos del mismo tick se evalúan juntos.

El host de referencia rechaza la edición de automatización de un dispositivo en la fuente congelada y puede agrupar descongelación y edición en una sola revisión. Una operación de deshacer recupera el archivo anterior byte por byte. [Host de referencia](../../../../../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

La captura ampliada comprueba los proyectos, las señales y las revisiones tras rechazar una edición y después de descongelar y editar en una sola operación, deshacer y rehacer. [Captura ampliada del DAW](../../../../../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

El verificador puede ejecutar un adaptador del DAW con un archivo de caso generado y comprobar los resultados. Las pruebas del adaptador usan capturas simuladas. [Interfaz del adaptador](../../../../../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

El nuevo renderizado sustituye un registro de congelación y añade un WAV enlazado, conservando el WAV anterior y las demás congelaciones. [Sustituir el WAV congelado](../../../../../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

Los hosts de referencia rechazan un render desactualizado tras un guardado concurrente y verifican el nuevo WAV al reabrir. Deshacer y rehacer restauran los ZIP exactos. [Guardado y deshacer del reemplazo](../../../../../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

La captura de un nuevo renderizado comprueba el guardado concurrente, el rechazo del render desactualizado, la selección del WAV nuevo y la restauración exacta al deshacer y rehacer. [Captura de nuevo renderizado](../../../../../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

La descongelación conjunta verifica las entradas de todas las pistas congeladas y elimina sus registros en un solo proyecto provisional. Conserva los WAV anteriores y los ajustes del mezclador. [Descongelar todas las pistas](../../../../../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

Los hosts de referencia guardan la descongelación conjunta en una revisión. Un guardado concurrente conserva ambos congelados y deshacer restaura el ZIP exacto. [Guardado y deshacer de la descongelación conjunta](../../../../../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

La captura de descongelación conjunta comprueba MIDI y audio, el guardado concurrente y la restauración exacta al deshacer y rehacer. [Captura de descongelación conjunta](../../../../../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)
