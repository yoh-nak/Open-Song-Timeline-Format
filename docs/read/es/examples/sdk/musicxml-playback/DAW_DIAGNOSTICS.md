<a id="diagnose-an-ostf-capture-from-a-daw"></a>
# Diagnosticar una captura OSTF de una DAW

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![Español](../../../../../images/nav/lang-es.svg)](DAW_DIAGNOSTICS.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)



Use esta guía para comprobar si un adaptador de DAW guardó el punto de control OSTFP correcto, conservó las grabaciones originales y exportó el audio en las posiciones esperadas. Las seis capturas de ejemplo usan datos sintéticos y se pueden ejecutar sin conexión.

<a id="diagnostic-fixture"></a>

<a id="run-the-six-sample-captures"></a>
## Ejecutar las seis capturas de ejemplo

Ejecute los comandos desde la raíz del repositorio con el SDK de Python de esta copia. Active un entorno virtual y use la instalación editable que aparece abajo.

```sh
python -m pip install -e sdk/python
python tools/bootstrap_baseline.py
```

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
```

El primer comando crea seis casos a 12 kHz con un solo defecto deliberado por caso. El segundo compara el código de salida y el JSON del verificador con `expectations.json` y presenta los resultados de todos los casos. Si la comprobación termina correctamente, el verificador detectó todos los defectos deliberados.

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --check
```

El juego de pruebas de 48 kHz ejecuta los mismos seis diagnósticos. En el caso de frecuencia incorrecta, el verificador espera 48 kHz y detecta 12 kHz. El informe JSON indica la frecuencia de muestreo que se probó.

| Defecto de captura | Código esperado | Qué revisar |
| --- | --- | --- |
| Falta un WAV de canal | `capture-files-missing` | Las rutas de `missingFiles` |
| Frecuencia de muestreo incorrecta | `wav-format-mismatch` | El formato de audio en `expected` y `observed` |
| Punto de control OSTFP incorrecto | `archive-state-mismatch` | Los valores que no coinciden de `stage` y `part` |
| Revisión de deshacer obsoleta | `save-trace-mismatch` | Los valores que no coinciden de `step` y `field` |
| Aceptación de tiempos reutilizada | `review-acceptance-failed` | El `step`, `stage` y `reason` |
| JSON de evidencia mal formado | `capture-json-invalid` | El `file`, `line` y `column` en caso de errores de sintaxis |

<a id="capture-json-diagnostics"></a>

<a id="read-a-capture-error"></a>
## Leer un error de captura

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

Este caso finaliza con el código 2 y escribe un solo objeto JSON en la salida de errores. Sus campos identifican la revisión de deshacer rechazada. Compare `expected` y `observed` antes de volver a ejecutar el adaptador.

El verificador acepta PCM mono de 16 bits con una cabecera WAV estándar o una cabecera WAVE_FORMAT_EXTENSIBLE que declare PCM entero y 16 bits válidos. Comprueba tanto la estructura como las muestras. Una tasa de bytes incorrecta, un bloque de datos duplicado o bytes fuera del contenedor RIFF generan el siguiente diagnóstico, aunque las muestras coincidan.

```text
wav-invalid
```

Para otro error, como `stem-pcm-mismatch` , el campo `frame` indica el primer fotograma que supera la tolerancia. Si toda la pista exportada coincide con otra salida de referencia, `referenceMatches` contiene los nombres de las salidas coincidentes. Pueden aparecer varios nombres si el guardado de otro editor y la operación de deshacer producen el mismo audio.

<a id="require-adapter-evidence"></a>

<a id="require-evidence-from-a-daw-adapter"></a>
## Exigir evidencias al adaptador de DAW

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --require-evidence --diagnostics-json
```

Use esta opción cuando la prueba deba verificar el conflicto de guardado, la operación de deshacer y las dos aprobaciones de temporización, además del audio.

| Archivo obligatorio | Evidencia que contiene |
| --- | --- |
| `save-trace.json` | Revisiones de guardado, conflicto, deshacer y rehacer |
| `review-proof.json` | Aprobación de la temporización antes y después del conflicto |
| `tempo.musicxml` | MusicXML original utilizado para la aprobación |

Los archivos que faltan se indican juntos. El directorio de salida se conserva para su revisión. El modo predeterminado verifica la evidencia si se proporciona. También acepta una captura que incluya solo los archivos OSTFP y WAV requeridos y los metadatos de captura.

<a id="replay-capture-report"></a>

<a id="replay-a-retained-capture-report"></a>
## Volver a verificar un informe de captura guardado

Guarde la salida JSON de la verificación o de la ejecución del adaptador junto con los archivos capturados. Al volver a verificar, se repiten las comprobaciones de JavaScript, del historial de guardado y de las aprobaciones de temporización registradas en el informe. Puede indicar explícitamente la nueva ubicación del historial o del archivo de aprobaciones.

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --verify-evidence daw-report.json --diagnostics-json
```

El verificador compara las identidades de los archivos OSTFP y WAV y comprueba los hashes registrados de los metadatos, el historial de guardado, el archivo de aprobaciones y el MusicXML, cuando están disponibles. Si un archivo ha cambiado, emite `capture-report-mismatch` con su ubicación y, para una pista de audio, la etapa y el canal. También se pueden verificar los informes anteriores usando las identidades y las comprobaciones que registraron.

Al comprobar el estado guardado de Manifest, Core y Production, el verificador compara los valores numéricos exactos y conserva los tipos JSON. Acepta representaciones decimales equivalentes e informa de un cambio de booleano a número como una discrepancia del estado del archivo.

Uso `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` para registrar el SHA-256 del ejecutable del DAW y del registro de transacciones facilitados. Use `--source-commit COMMIT` con un SHA completo de Git para registrar la revisión de origen y la identidad del verificador. Ambas opciones funcionan con `verify` y `run-adapter`. Al volver a verificar el informe, repita las opciones utilizadas al crearlo. El operador indica la relación entre los archivos y la captura.
