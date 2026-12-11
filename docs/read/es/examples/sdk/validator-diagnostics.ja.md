<a id="validatorでostfとostfpの診断を読む"></a>
# Leer los diagnósticos del validador de OSTF y OSTFP

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/validator-diagnostics.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/validator-diagnostics.ja.md) [![Español](../../../../images/nav/lang-es.svg)](validator-diagnostics.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/validator-diagnostics.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/validator-diagnostics.ja.md)



Ejecutar SDK de desarrollo que se ocupa de candidatos fiables 5.4 y 6.0 en un entorno instalado. Las versiones npm y Python pueden ser iniciadas con el mismo nombre de comando. Si se verifican ambos, se utilizan las mismas entradas en cada entorno de instalación.

```sh
ostf-validate --auto-core score.ostf
ostf-validate --auto project.ostfp
```

Un solo puntuación es el texto JSON, y el paquete determina la versión de Manifest dentro de ZIP. Si la versión está disponible, la versión está estable. `--core` o sólo el nombre de los archivos, para el candidato. `--candidate-core` O el `--candidate` Utilice la misma prueba directamente.

```mermaid
flowchart TD
    Input["単体Score または OSTFP"] --> Read["入力を制限付きで読み取る"]
    Read -->|読み取り失敗| Io["input"]
    Read --> Detect["JSON本文またはManifestで版を判別"]
    Detect -->|判別失敗・未対応版| Format["format-detection"]
    Detect -->|固定5.4| Baseline["固定版の検証"]
    Detect -->|候補6.0| Candidate["候補版の検証"]
    Baseline --> Report["診断と終了コードを確認"]
    Candidate --> Report
```

<a id="audio-modelの診断と保留render"></a>
## Diagnóstico y mantenimiento de Audio Model Render

`ostf-validate --audio-model --auto project.ostfp` Se emite Render que ha reservado el examen por falta de posición de diagnóstico y predicción del Audi Model. También se pueden ver los ejemplos de API de ambos SDK.[Exemplos de Audio Model](ostfp-audio-model.md#candidate-ostfp-200)

<a id="診断の例"></a>
## Un ejemplo de diagnóstico

Los siguientes dos se han entregado el mismo archivo a la versión npm y Python instalada aisladamente y han confirmado el mismo JSON con el código final 1.

**Proyecto Core `6.0.0-draft.1` El `--auto-core` Si lo entregamos.**

```json
{
  "reportVersion": 1,
  "stage": "format-detection",
  "diagnostics": [],
  "error": {
    "code": "SDK.UNSUPPORTED_FORMAT",
    "message": "Expected an OSTF Core 5.4.0 or 6.0.0 Score."
  }
}
```

Verificar la versión que utilizó el autor. Cuando se hace un archivo de proyecto en formato candidato, se utiliza la operación de transición del Converter correspondiente.

**Candidatos a Core `ppq` En caso de 0**

```json
{
  "reportVersion": 1,
  "stage": "candidate-core",
  "diagnostics": [],
  "error": {
    "code": "SDK.INVALID_STRUCTURE",
    "message": "Expected song.title and integer ppq in [1, 960000]."
  }
}
```

Esta entrada se clasifica como una versión candidata. Creado en el `ppq` Corregir el valor y revisarlo de nuevo. Candidatos en OTP. `SDK.INVALID_MANIFEST` En caso de salida, verifique la versión del documento de paquete, referencia a Production y SHA-256 . El diagnóstico y el tratamiento automático. `stage` y `error.code` Utilice, para las personas. `message` Se utilizan para confirmar los detalles.

Si el candidato quiere ver el vocal que no existió en el horus de la calificación `SDK.UNRESOLVED_RESOURCE` Devolveremos el. La etapa de los escores. `candidate-core`En el OSTF. `candidate-package` Y es. Aunque la forma de la declaración se ajusta al esquema, el vocal real debe ser definido. Creado por Horus. `memberTrackIds` Póngase en contacto con el ID de Vocal dentro del mismo Special Tracks.

Candidatos a la Interchange Source `SDK.UNRESOLVED_RESOURCE` Cuando salga,`interchange.sources[].resourceId` Identificar el ID. `resources` Asegúrese de que hay.`SDK.STALE_ARTIFACT` En el caso de que la fuente y los recursos se `sha256` y lo acercaremos. La prueba SHA-256 de los activos en sí verifica la OSTFP vinculada a los activos.

<a id="midiテイクの選択を確認する"></a>
## Consulte la opción de MIDI Take.

Las aplicaciones pueden ejecutar la misma comprobación en un Score independiente mediante las importaciones de Validation. Estos ejemplos devuelven diagnósticos y conservan intacto el archivo de origen. [Versión y alcance](../../sdk/API_ARCHITECTURE.ja.md#validation-entry-points)

```javascript
import { readFile } from "node:fs/promises";
import { validateCandidateCoreTakeGroups } from "ostf-sdk-development/validation";

const score = await readFile("examples/sdk/midi-take-selection.candidate.ostf");
console.log(validateCandidateCoreTakeGroups(score, 10000, 1000).diagnostics);
```

```python
from pathlib import Path
from ostf_sdk.validation import validate_candidate_core_take_groups

score = Path("examples/sdk/midi-take-selection.candidate.ostf").read_bytes()
print(validate_candidate_core_take_groups(score, 10000, 1000).diagnostics)
```

`ostf-validate --auto-core examples/sdk/midi-take-selection.candidate.ostf` Así que, manteniendo el clip grabado, puedes comprobar el resultado elegido por un comp sin sonido. Copiar el ejemplar. `activeCompId` El `"absent"` Cuando se cambia, Validator termina con el código 1. `unresolved-active-comp` Devolveremos el. El JSON Pointer `/takeGroups/0/activeCompId` Y es. Los mismos resultados se han registrado en OSTF. `--auto` Si lo hacemos, se diagnostica. `memberPath` Se incluye el pasaporte de escores indicado en Manifest.[Candidato de puntuación](../../../../../examples/sdk/midi-take-selection.candidate.ostf)

En la versión fija de OSTFP con la misma elección,`ostf-convert plan-migration project.ostfp` Se puede comprobar la posibilidad de transferencia. En caso de que el código final se haya terminado 1.`blockers` De todos los puntos. `path` y `pointer` ¿Qué es lo que hacemos?`migrate-draft` También terminará en esta etapa para que pueda mantener las entradas y los archivos de salida existentes.

<a id="edition-package-validation"></a>

<a id="60-ostfpの診断をsdkから取得する"></a>
## Leer diagnósticos de OSTFP 6.0 desde el SDK

El SDK y la CLI usan las mismas comprobaciones de OSTFP 6.0. Cuando se conoce la ubicación, el informe indica el nombre del miembro y el JSON Pointer.

| Objetos | Contenido |
| --- | --- |
| `diagnostics` | Hallazgos como una selección de toma sin resolver. |
| `error` | Código y mensaje cuando no puede continuar la validación. |
| `errorMemberPath` / `errorPointer` | Nombre del archivo interno y JSON Pointer del error que detuvo la validación. La CLI incluye cada campo cuya ubicación conoce. |

Por ejemplo, si la entrada de Reproducibility `resources[32]` pertenece a un ciclo, el diagnóstico devuelve el nombre del archivo interno y `/resources/32/dependencies` . Cuando hay más de 32 hallazgos, el mismo archivo interno recibe además `SDK.RESOURCE_LIMIT` como aviso. La CLI termina con código 1 cuando emite diagnósticos.

Si un ciclo o una dependencia no resuelta impide abrir el paquete, la CLI conserva el comportamiento publicado e informa `"error": { "code": "SDK.INVALID_MANIFEST" }` . Los detalles con su ubicación aparecen en `diagnostics` . Si se rechaza el paquete, no se emite el inventario.

```javascript
import { readFile } from "node:fs/promises";
import { validateEditionOstfp } from "ostf-sdk-development/validation";

const input = await readFile("examples/6.0/a-path-into-the-chorus.ostfp");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const report = await validateEditionOstfp(input, limits);
console.log(report.diagnostics, report.error, report.errorMemberPath, report.errorPointer);
```

```python
from pathlib import Path
from ostf_sdk.validation import OstfpLimits, validate_edition_ostfp

data = Path("examples/6.0/a-path-into-the-chorus.ostfp").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
report = validate_edition_ostfp(data, limits)
print(report.diagnostics, report.error, report.error_member_path, report.error_pointer)
```

<a id="generation-context-validation"></a>

<a id="同梱した生成スナップショットを確認する"></a>
## Comprobar la instantánea de generación incluida

Si el Generation Context seleccionado no existe, la validación se detiene e identifica el documento de generación interno y el campo de selección.

```json
{
  "stage": "candidate-package",
  "error": { "code": "SDK.INVALID_MANIFEST" },
  "errorMemberPath": "generation.json",
  "errorPointer": "/activeContextId"
}
```

Una vez validadas las declaraciones, un vínculo ausente o un ZIP ilegible genera un diagnóstico que señala la referencia en el documento de generación. Revise esa referencia, el vínculo en el Manifest y el ZIP al que apunta.

```json
{
  "memberPath": "generation.json",
  "pointer": "/contexts/0/projectResourceId",
  "keyword": "SDK.UNRESOLVED_RESOURCE"
}
```

Para investigar una entrada incompleta, puede partir de un ejemplo válido. [Ejemplo que crea los documentos adjuntos](../../../../../examples/sdk/full_companions.py)

<a id="音声compの端数フレームを確認する"></a>
## Verificar el cuadro de los números finales de la Compa de voz.

`ostf-validate --audio-take-groups --auto project.ostfp` Puedes comparar la salida de Región almacenada con el Take original. Por ejemplo, si se asigna un activo de 100 cuadros a 3 Tick y sólo se utiliza 1 Tick en el centro, la posición ideal de inicio es 100/3 y la posición final es 200/3 cuadros. Si el inicio es de 33 y la longitud es de 34 cuadros, aunque los genes y los fíos coinciden, hay una diferencia entre las zonas de almacenamiento [33, 67) y las zonas ideales.

Este ejemplo de diagnóstico `crop-phase-differs` Y es. Mostrar la región de salida. `pointer` En el diagnóstico, `cropCheck.idealFrameRange` Por favor, veamos con nosotros.

```json
{
  "start": { "numerator": "100", "denominator": "3" },
  "end": { "numerator": "200", "denominator": "3" }
}
```

La molécula y la división son una línea de letras de diez grados. El punto final es el coordenado de marco del activo original y no incluye la posición final. El diagnóstico muestra las diferencias entre ambas zonas. Véase el modo de rotación que el anfitrión ha adoptado en la parte creada del archivo.

<a id="終了コード"></a>
## Código finalizado

| Código finalizado | Tratado |
|---|---|
| `0` | La verificación indicada se realiza. |
| `1` | Detectar el problema mediante la identificación o verificación de la forma. de JSON. `stage`、`error`、`diagnostics` Recordar el registro. |
| `2` | Error en la lectura de los archivos o el uso del comando. El error de la lectura es JSON. `input`Los errores de uso confirman el error estándar. |

[Procedimiento de Validator](../../sdk/README.md#ostfp-validator-cli) · [Conformidad y adecuación del candidato.](../../spec/6.0/CONFORMANCE_AND_VERSIONING.md#coremanifestproductionの版照合)
