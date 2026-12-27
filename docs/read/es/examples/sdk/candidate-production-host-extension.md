<a id="候補ostfpのホスト拡張を保存する"></a>
# Guardar extensiones del anfitrión en un OSTFP candidato

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-production-host-extension.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-production-host-extension.md) [![Español](../../../../images/nav/lang-es.svg)](candidate-production-host-extension.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-production-host-extension.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/candidate-production-host-extension.md)



El objetivo es la OSTFP, que está acompañada de Production. En este caso, el propio gestor lo gestiona. `org.example.daw` Conservar la configuración. Mantenga la longitud de SHA-256 de ZIP en el momento de comenzar la edición y entregue el ZIP actual en el momento de la confirmación. Si se ha confirmado otra edición antes, el SDK `SDK.STALE_ARTIFACT` Devolveremos el.

## TypeScript

```ts
const namespace = "org.example.daw";
const version = "1";
const context = { candidate: true };
const previous = await inspectOstfpProductionHostExtension(openedBytes, limits, namespace, version, context);
const base = await ByteSequence.capture(openedBytes, limits.maxArchiveBytes).identify();
const write = previous ? replaceCandidateProductionHostExtension : addCandidateProductionHostExtension;
const payload = new TextEncoder().encode(JSON.stringify({ toolOrder: ["scale", "velocity"] }));
const output = await write(currentBytes, base, limits, namespace, version, payload);
const saved = await inspectOstfpProductionHostExtension(output.copyBytes(), limits, namespace, version, context);
```

## Python

```python
import json

namespace, version = "org.example.daw", "1"
previous = inspect_ostfp_production_host_extension(opened_bytes, limits, namespace, version, candidate=True)
base = ByteSequence.capture(opened_bytes, limits.max_archive_bytes).identify()
write = replace_candidate_production_host_extension if previous else add_candidate_production_host_extension
payload = json.dumps({"toolOrder": ["scale", "velocity"]}).encode("utf-8")
output = write(current_bytes, base, limits, namespace, version, payload)
saved = inspect_ostfp_production_host_extension(output.copy_bytes(), limits, namespace, version, candidate=True)
```

`openedBytes` / `opened_bytes` El ZIP en el momento de la edición.`currentBytes` / `current_bytes` Antes de que el ZIP,`limits` Es el límite de lectura del SDK que establece el anfitrión. Asegúrese de que no hay cambios en los estándares en las transacciones de la parte anfitriona antes de guardar el ZIP devuelto. Los huéspedes que ofrecen Undo mantendrán los trabajos pre-confirmados.

Si lo eliminamos,`removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` Entrega el mismo paquete, identificador, espacio de nombre y versión. Si hay un Render almacenado, una prueba incorporada y un hash de producción que se refieren a Expresión o DSP, es necesario revisar separadamente.

[API Referencia](../../sdk/API_REFERENCE.md)

<a id="固定54のホスト拡張を移行前に確認する"></a>
## Verificar la extensión de host de 5.4 fijo antes de cambiar

Si hay una extensión de alojamiento en Production con un OSTFP fijo 5.4, la transición de diseño estándar vuelve a revisar los documentos objeto. En el TypeScript. `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`En Python. `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` Se puede utilizar para obtener el identificador de ZIP original y el original Production objeto de la revisión. Diagnóstico `draft-production-review-required` En base a los pasaportes de documentos, el responsable de la transición puede identificar el objeto.

Para avanzar en la transición, el propietario de la extensión verifica el ID, la modificación, el rango y el estado externo de los puntos que se refiere. Si se puede comprobar que la dependencia se establece en el nuevo puntual, el propietario `transferReviewedProductionHostExtension` O el `transfer_reviewed_production_host_extension` En el momento de la revisión se registra con el ID de ZIP y candidato, el espacio y la versión del nombre del objeto, y el JSON revisado. Dependiendo de los resultados de la confirmación de dependencia, el propietario puede usar el pagamento original o entregar el pagamento adaptado a su candidato. Mantenga el ZIP original y los documentos de revisión para que pueda rastrear los resultados de la evaluación.

```ts
const migrated = await transferReviewedProductionHostExtension(
  currentBaselineBytes, reviewedBaselineIdentity,
  currentCandidateBytes, reviewedCandidateIdentity,
  limits, "org.example.host", "1.0", reviewedPayload,
);
```

```python
migrated = transfer_reviewed_production_host_extension(
    current_baseline_bytes, reviewed_baseline_identity,
    current_candidate_bytes, reviewed_candidate_identity,
    limits, "org.example.host", "1.0", reviewed_payload,
)
```

Los dos identificadores se obtienen al comienzo de la revisión,`reviewedPayload` / `reviewed_payload` Se entrega un UTF-8 bits de los objetos JSON confirmados por el propietario. El SDK confirma que existe una extensión especificada originalmente y que el candidato no tiene el mismo espacio de nombre y el grupo de versiones. Si uno de los ZIP ha cambiado, revise el contenido actual.

<a id="global-lane-audition"></a>

<a id="グローバルレーンのtool試聴を保存復元する"></a>
## Guardar y Restaurar Global Lane Tool Listening

Si usted elige un carril global como un código o escala, el host dibujará una fuente de sonido dedicada y orden FX del carril ID.La información de música del carril permanece en el elemento existente de Core, y el escenario de escucha está en la sesión de producción. `hostExtensions` Guárdalo.No consolidado `.ostf` Al trabajar con la misma configuración, el host lo gestionará.

```mermaid
flowchart LR
  C["Coreのグローバルレーンと選択範囲"] --> H["ホストが試聴を開始"]
  P["OSTFPのProduction Session hostExtensions"] --> R["レーンIDから音源・FXを照合"]
  R --> H
  H --> I["割り当てた音源"]
  I --> F["FXを配列順に処理"]
  F --> O["ホストの試聴出力"]
```

Un ejemplo de una carga útil única que utiliza un contrato de almacenamiento existente.Namespace `org.example.lane-audition` Versiones `1` es para la muestra.El ID de carril y el ID de ranura son compatibles por el host.

```json
{
  "routes": [
    {"laneId": "harmony.chords", "instrument": "chord.keys", "effects": ["filter", "delay"]},
    {"laneId": "harmony.scales", "instrument": "scale.keys", "effects": ["gain"]}
  ]
}
```

| Objetos | ⁇ |
|---|---|
| `routes[].laneId` | Identificadores estables definidos por el host.No depende del nombre de la pantalla o de la posición en la pantalla.Especifique el mismo carril sólo una vez. |
| `routes[].instrument` | ID lógico para resolver la ranura de fuente de sonido.Las estaciones soportan plug-ins y fuentes de sonido integradas. |
| `routes[].effects` | Array de los IDs lógicos de las ranuras FX dispuestas en el orden de procesamiento.El array vacío es sólo una fuente de sonido.Cada carril tiene una ruta de procesamiento dedicada. |

El host es responsable de resolver la entidad del plugin, preset y estado binario.En la implementación que se refiere al dispositivo de producción existente, el estado del dispositivo y la combinación del material son [¿Leer columnas de dispositivo y ??](ostfp-production-attachment.md) ??El camino absoluto del archivo se coloca en la configuración local del host.Si no hay carril correspondiente, o si la fuente de sonido especificada o FX no se puede resolver, se conservará la asignación guardada.La muestra detiene la preparación de la escucha en la unidad de carril.

Al guardar, llame a la API de adición/reemplazamiento anterior y lea la extensión aplicable cuando vuelva a abrirse.Si desea escuchar la herramienta, el host gestionará el inicio/stop de la selección y la audiencia, y sólo proporcionará un evento de prueba para la ruta resuelta.Números pistas MIDI, CC, Bend y ATs no se crean en la puntuación. `track-tick-range` Si desea utilizar la prueba de audición para el carril global, necesita estar de acuerdo con los diferentes temas y habilidades.

Este ejemplo ?? s recuperación de lectura y asignación.Es necesario verificar el ID lógico entre los anfitriones de otras empresas, como la aplicación y la escucha del estado real.Si usted tiene otros documentos dependiendo del digest de producción, siga la edición existente? s.

```sh
python -B examples/sdk/global-lane-audition.py
```

[Python Prueba de ida y vuelta](../../../../../examples/sdk/global-lane-audition.py)
