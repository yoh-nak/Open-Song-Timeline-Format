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
| `inputProjectSha256` | SHA-256 del ZIP OSTFP exacto que se usó para renderizar. En un reemplazo identifica el ZIP congelado anterior. Registra la procedencia y permite comprobar la vigencia antes de guardar. El ZIP que contiene el registro tiene una identidad independiente. |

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

Los SDK inspeccionan registros de congelación de Production y conservan los bien formados aunque falle una declaración referida. El lector OSTFP opcional resuelve el vínculo explícito y coteja WAVE PCM entero mono o estéreo con su declaración y duración exacta redondeada hacia arriba. Admite finales dentro de Timeline y hasta 128 tramos de tempo escalonado. Confirma el medio guardado y los tiempos en ese ámbito. El host verifica procedencia, reproduce y confirma congelar o descongelar. [Ejemplos de inspección](../../examples/sdk/track-freeze/README.md#check-an-embedded-render)

El SDK prepara una congelación renderizada externamente para un proyecto lineal. Verifica el hash del ZIP, el canal, la cobertura del origen y el render. El ZIP de salida incluye WAV, vínculo y registro. Conserva los bytes originales para guardado condicional o Undo. El host renderiza, reproduce y coteja la identidad del ZIP al confirmar. [Preparar un render](../../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

El render explícito usa la misma estructura y un ID libre. Un candidato sustituye el registro del canal y conserva el WAVE anterior y su vínculo para reutilización y Undo. Los lectores del borrador usan el registro nuevo normalmente. El host renderiza la cadena activa original desde la entrada congelada y guarda de forma condicional. [Reemplazar un render](../../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

La descongelación en borrador coteja el hash actual y las entradas guardadas en el mismo subconjunto lineal. Retira solo el registro elegido y conserva renders, vínculos, mezclador y demás congelaciones. Si el canal ya está activo, devuelve el ZIP original exacto. El host verifica los dispositivos y guarda el candidato completo de forma condicional. [Preparar la descongelación](../../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

La descongelación total puede validar cada pista y retirar todos los registros en un candidato. Conserva recursos renderizados y vínculos. Si falla cualquier reactivación, no se devuelve candidato. Puede preparar un proyecto para reproducción activa con el formato Production publicado tras comprobar capacidades del host de destino e informar del cambio. [Descongelar todas las pistas](../../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

Los hosts verifican una revisión guardada para dos pistas, el conflicto con un guardado del mezclador, la reapertura con el lector publicado y la recuperación exacta del ZIP en Undo y Redo. [Guardar y deshacer el cambio total](../../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

Node.js y Python guardan y descongelan mediante puntos SQLite con control de revisión y verifican cada ZIP reabierto y recibo. El caso de una región elige el WAV original o congelado antes del mezclador y lee una muestra distintiva. Undo recupera el ZIP exacto. Se conserva el guardado concurrente ganador y, tras recargar, la descongelación conserva su ganancia. [Ejecutar los hosts](../../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

Al renderizar de nuevo, cotejan el hash del ZIP y el guardado condicional. Tras un guardado concurrente, recargan el ganador y rechazan el hash antiguo. Reabren el reemplazo, seleccionan el WAV nuevo y comprueban ZIP exactos en Undo y Redo. [Guardar y deshacer un reemplazo](../../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

El host rechaza editar el dispositivo de origen congelado, pero admite el fader. Una operación combinada publica descongelación y edición en una revisión. Si el segundo paso falla, se conserva el proyecto congelado. El éxito usa un guardado condicional y un Undo. [Edición congelada y operación combinada](../../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

La captura independiente puede incluir una edición rechazada, una operación combinada fallida y una correcta con Undo y Redo. La prueba compara archivos, señales aisladas y transiciones de revisión. Los resultados actuales usan capturas sintéticas. [Captura ampliada](../../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

La entrada opcional de línea de comandos pasa los requisitos, ejecuta el adaptador y verifica sus archivos. Las pruebas usan un subproceso simulado. La evidencia de un DAW independiente requiere conectarlo a su mezclador y operaciones reales. [Interfaz del adaptador](../../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

La captura de reemplazo comprueba el guardado concurrente, el rechazo de revisión y hash antiguos, ambos vínculos WAV y Undo/Redo exactos. Compara señales con el render vinculado y registra el recurso seleccionado que se informó. [Capturar un reemplazo](../../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

La captura de descongelación total comprueba conflicto de guardado y rechazo del hash antiguo con una pista MIDI y una de audio congeladas. Verifica ambas entradas al descongelar y los ZIP exactos tras Undo y Redo. [Captura de descongelación total](../../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

Una prueba MIDI compara 360 000 fotogramas PCM con un instrumento e inserto de prueba. Bajar el fader congelado cambia el envío postfader y mantiene el prefader. Descongelar restaura los dispositivos y conserva el fader nuevo. Ambos SDK exponen los puntos de toma. Falta probar reproducción integrada de DAW y plug-ins. [Flujo y mediciones](../../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

La aceptación inicial de reproducción y transacción usa un canal MIDI y otro de audio. Comprueba que no haya doble reproducción, conserva cadena y bytes originales, prueba ediciones de mezclador mientras está congelado y rechaza confirmaciones obsoletas o incompletas.

Antes de preparar congelación o descongelación, el SDK revisa las regiones originales. El intervalo declarado debe caber en el recurso vinculado y los fundidos en la región. Para WAVE PCM entero reconocido coteja fotogramas, frecuencia y canales con los bytes. Si falla, no prepara un candidato. [Preparación y límites del origen](../../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

Para Portable DSP activo se verifican grafo, ranuras y vínculos. Se evalúan `deviceControl.enabled` y `deviceControl.bypass` juntos en el intervalo congelado o toda la línea activa al descongelar. Los puntos del mismo tick actúan juntos y el final es exclusivo. Al cambiar Production se actualizan su referencia en Portable DSP y el hash en Manifest dentro del candidato. Grafo y recursos se conservan para descongelar. El host verifica la ejecución. [Dependencias Portable DSP](../../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

La captura admite seis OSTFP y cuatro pistas PCM por punto para MIDI o una sola región nativa. Para audio resuelve el WAV original y coteja desplazamiento y posición. Compara estado y señales, incluidos rechazo obsoleto y Undo. Se prueba con datos sintéticos. La evidencia independiente exige archivos del mezclador y operaciones reales del DAW. [Procedimiento y verificación](../../examples/sdk/track-freeze/README.md#check-a-daw-capture)
