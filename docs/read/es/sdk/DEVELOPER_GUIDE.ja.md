<a id="ostf-sdk-開発者マニュアル"></a>
# Manual de desarrollo del SDK

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/DEVELOPER_GUIDE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/DEVELOPER_GUIDE.ja.md) [![Español](../../../images/nav/lang-es.svg)](DEVELOPER_GUIDE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/DEVELOPER_GUIDE.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/DEVELOPER_GUIDE.ja.md)



[Leer la consonante que precede a una nota](../../../guides/es/score.md#phoneme-window) · [Leer la letra de un pasaje vocal](../../../guides/es/score.md#lyric-window)

[Elige un SDK para tu aplicación y prueba los ejemplos de C++ y Rust](../../../OVERVIEW.es.md#choose-sdk)

En el SDK 0.5.0 puedes elegir, para cada Visit de una canción, si una pista reproduce una toma fijada o guarda silencio. [Silenciar el acompañamiento en la segunda pasada](../../../guides/es/score.md#visit-parts)

Para la pantalla de edición de un solo puntuación, se utiliza Source Tick y Performance Tick para la exhibición de juegos que incluye repitas. Sólo la segunda vez se puede probar el ejemplo de comp en ambos idiomas. [Mapa y procedimiento](../../../guides/es/score.md#visit-note-window)

[Referencia ilustrada de las API](../../../../sdk/reference/README.es.md)

[Probar la búsqueda de las notas en SDK 0.5.0](../../../guides/es/score.md#note-window) · [El valor de la API y el valor de regreso](API_REFERENCE.md#read-a-lite-note-window)

Si quieres integrar la versión distribuida en una nueva aplicación,[Imágenes de Instalación.](../../../guides/es/start.md)O el[El Código Codex y el Código Claude.](../../../guides/es/build.md)Puede comenzar desde entonces.

[Recopilación de los códigos y vocales.](../../../guides/es/score.md) · [Colaboración y creación.](../../../guides/es/sessions.md) · [Introducción del proceso de procesamiento de voz.](../../../guides/es/audio.md)

[MIDI](../../../guides/es/score.md#midi-messages) · [JavaScript](../../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../../examples/sdk/score-expression/read-midi.py)

<a id="分散生成再現性のある新規プロジェクトを開く"></a>
## Desarrollar nuevos proyectos distribuidos, producidos y renovables.

[Sólo se utilizan las bibliotecas estándar.](../../../../examples/sdk/full_companions.py)El `python examples/sdk/full_companions.py exercise.ostfp` y ejecutarlo. Identificar el nombre de salida no utilizado. Los snapshots ZIP que almacenan el estado musical original se comparten con el contexto de producción y los documentos reproductivos. Identificar los mismos recursos en cada documento. `base` Por lo tanto, también se especifica el pasaporte y el tipo de documento de referencia.

```python
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=16)
project = open_project(Path("exercise.ostfp").read_bytes(), limits)
snapshot = project.resolve_resource("generation.json", "generationResource", "base")
assert open_project(snapshot.copy_bytes(), limits).score.original.copy_bytes() == project.score.original.copy_bytes()
```

En el ZIP anterior. `ostf-validate --auto exercise.ostfp` Al ejecutar, se combinará el trabajo real de la producción de snapshots con otros recursos del propietario y también se examinará el gráfico de referencia de los documentos reproductivos. Cuando el puntuación de la snapshot se cambia con otra canción, todo el SHA-256 fuera se repite. `generation.json` y `/contexts/0/projectResourceId` Devolver el diagnóstico.

Tipo en la misma entrada. `openProject` y `resolveResource("generation.json", "generationResource", "base")` Utilice el . El primer ejemplo asegura que el resultado original coincide. Para la ejecución de la fuente de sonido, la transferencia de los poderes de la sesión y la contratación de los candidatos a la producción, cada uno necesitará una operación adecuada.

<a id="単体スコアとプロジェクトを同じ入口で開く"></a>
## Abriendo un solo puntuación y un proyecto en la misma entrada.

DAW, aplicaciones web y convertidores reciben las tareas. Recuperar el nombre de la canción,`original` Puede recuperar el mismo trabajo que la entrada. Al resolver el activo, mantenga el control de OSTFP. Por ejemplo, la entrada es de 2 MB, el número total de entradas es de 2 MB y el máximo de 100 miembros.

```typescript
import { openProject } from "ostf-sdk-development";
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
const opened = await openProject(inputBytes, limits);
const title = ("score" in opened ? opened.score : opened).title;
const savedBytes = opened.original.copyBytes();
```

```python
from ostf_sdk import OstfpInspection, OstfpLimits, open_project
limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=100)
opened = open_project(input_bytes, limits)
title = (opened.score if isinstance(opened, OstfpInspection) else opened).title
saved_bytes = opened.original.copy_bytes()
```

<a id="自作スコアを新規プロジェクトとして保存する"></a>
## Conservar el puntuación como un nuevo proyecto.

[6.0 puntuaciones en el cielo](../../../../examples/sdk/empty-score.ostf)960 PPQ, 120 BPM y 4/4 para nuevos proyectos sin notas y activos. El ejemplo de arriba. `limits` He leído este archivo. `scoreBytes` O el `score_bytes` Utilice para especificar el ID del proyecto y el nombre de exhibición que el anfitrión gestiona.

```typescript
import { packageScore } from "ostf-sdk-development";
import { writeFile } from "node:fs/promises";
const project = await packageScore(scoreBytes, limits, "song-001", "最初の曲");
await writeFile("song-001.ostfp", project.original.copyBytes(), { flag: "wx" });
```

```python
from ostf_sdk import package_score
project = package_score(score_bytes, limits, "song-001", "最初の曲")
with open("song-001.ostfp", "xb") as destination:
    destination.write(project.original.copy_bytes())
```

El título del Manifiesto será nombrado por la parte de la llamada y el título y el trabajo completo del Score que se almacenará se mantendrán originales. 5.4 también se puede utilizar el mismo procedimiento. Para guardar un proyecto existente con activos adicionales, utilice el controlador de todo el proyecto.

<a id="portable-dspでステレオ音声を遅延させる"></a>
## Portable DSP para retrasar el sonido de estero

Ejemplo de OSTFP `inspectOstfp` O el `inspect_ostfp` y se abre. En comparación con las entradas estereotias de 48 kHz que el anfitrión entrega, el gráfico duplica su espesor y retrasará los 2 ramos. Los siguientes ejemplos de Python procesan la entrada de un marco y el telón de dos marco.[Proyecto de entrada](../../../../examples/sdk/serial-delay.ostfp)y[Definición del gráfico](../../../../examples/sdk/serial-delay.dsp.json)

```python
import struct
options = dict(sampleRateHz=48000, channels=2, includeTail=True,
               maxFrames=3, maxNodeSamples=12, maxDelaySamples=4)
result = render_portable_dsp_serial(project, "delayed-inversion", struct.pack("<2d", 1, -0.5), options)
if result["status"] == "complete":
    print(struct.unpack("<6d", result["output"].copy_bytes()))  # (0, 0, 0, 0, -2, 1)
```

En el TypeScript. `await renderPortableDspSerial(project, "delayed-inversion", inputF64le, options)` Utilice el . La entrada y la salida son pequeños indianos, manteniendo la orden de los canales dentro del marco. El ejemplo `compensationFrames` Es uno, por lo que cuando el anfitrión se coloca en la canción, se retira 1 de la posición del marco de producción. Cuando hay un valor no limitado. `failure` La posición y `completedFrames` Verificar el .

<a id="保存したjsonをバイト単位と値単位で比較する"></a>
## Comparar los JSON almacenados en unidades de bits y unidades de valor.

Despliegue el material estándar y, después de construir TypeScript, ejecuta uno de los siguientes desde la raíz del repositorio.

```text
node examples/sdk/observe_equality.mjs
python examples/sdk/observe_equality.py
```

Los dos archivos en el caso fijo 09 representan el mismo valor como JSON, mientras que los bajos de almacenamiento son diferentes en 25 y 36 bajos. El ejemplo es `different-stored-bytes` Evaluar y presentar un documento con cuatro observaciones en la salida estándar. El final `unmet` En este caso, los tres primeros datos fueron conservados por el autor. `not-run` Y es. El OSTFP original puede seguir siendo visto. Cuando se integra en su propio anfitrión, entregue a un observador real y la plataforma y alinear el proyecto objeto con el documento anterior SHA-256 acompañado de los resultados.[La comparación y el límite posible.](API_REFERENCE.md#record-a-packaged-equality-observation)

<a id="expressionのカーブを曲の時計で読む"></a>
## Lea la canción en el reloj de la canción.

El caso estándar 03 `inspectOstfp` O el `inspect_ostfp` Se abre y busca la energía de 15, 360 Source Tick desde la curva. El límite de lectura es el de tres puntos que se recogen en esta línea.

```ts
const sample = await sampleExpressionSourceLane(project, "energy.main", 15360, 3);
console.log(sample.value, sample.unit); // 0.5 normalized
```

```python
sample = sample_expression_source_lane(project, "energy.main", 15360, 3)
print(sample["value"], sample["unit"])  # 0.5 normalized
```

Este valor se calcula a partir del punto de Reno. No se necesitan cambios en el precio del sonido, como notas de 64 minutos, y si se entrega la posición dentro del clip, se corregirá primero a la posición superior al Score. En el final 61,440 no hay valor, y en la nota inicial de la puntuación se mantiene la velocidad de 80 almacenada por el autor. Las versiones que se utilizan para calcular son de vuelta. `archiveIdentity` y `expressionSha256` Puedes estar en contacto.[Exemplos y límites.](../../../../sdk/fixtures/expression-source-lanes.json)

<a id="expressionの値をノートのベロシティへ写す"></a>
### Escribe el valor de la expresión en la velocidad de la nota.

En el caso de la Figura 03. `velocity.main` El valor de la energía de la curva es de 0,25 a 40-120. El siguiente ejemplo es que el anfitrión verifica la limitación de esta nota en esta entrada y lo utiliza después de permitir 60 propuestas. Los huéspedes reales utilizan los dijetos que se mantienen durante la revisión.

```ts
const permits = request => request.archiveSha256 === reviewedArchiveSha256 &&
  request.trackId === "lite.melody" && request.clipId === "lite.clip.1" &&
  request.noteId === "lite.note.1.1" && request.atTick === 0 && request.velocity === 60;
const { report } = await interpretExpressionVelocity(project, "velocity.main", "measured.1", 3, permits);
console.log(report.evaluations[0].value); // 60
```

En Python se puede realizar el mismo análisis. `interpret_expression_velocity(project, "velocity.main", "measured.1", 3, permits)` que lo entregan. Conocer la interpretación en el ID. `velocity.conflict`En el límite máximo de los puntos se especifican 4. En el caso de que dos líneas del mismo nivel tengan diferentes valores, el resultado es `priority-tie`y Después de cualquier cálculo, el valor de almacenamiento del puntuación es 80 y el anfitrión verifica de nuevo la frescura de la entrada antes de la contratación.[El caso de ejecución](../../../../sdk/fixtures/expression-velocity.json)

<a id="編集前後のスナップショットから提案を作る"></a>
## Hacer una propuesta de snapshots antes de la edición.

Prepara la edición y después de la edición, el 5.4 OSTFP está disponible. Utilice el mismo ID de proyecto para ambos, para agregar los documentos y los activos necesarios. Si quieres empezar con un proyecto familiar, primero `projectOstfpMusicalSnapshot`／`project_ostfp_musical_snapshot` Crea un snapshot musical.

Los ejemplos de entrada que coinciden con el ejemplo fijo 08 permiten la modificación del nombre de la canción y el ID de la revisión de los Scores y protegen la línea de tiempo, las letras y el track. Exemplos de entrada. `origin` y `authored-fixture` Y es. La propuesta que el usuario ha presentado. `user-authored` Dejo que se especifique.[Exemplos de entrada](../../../../examples/sdk/score-proposal-intent.json)

```js
const intent = await readFile("examples/sdk/score-proposal-intent.json");
const proposal = await makeEfficientProposal(beforeBytes, afterBytes, intent, {
  ...zipLimits, maxInventoryBytes: 10000, maxRecordBytes: 30000,
  maxProposalBytes: 10000, maxMessageBytes: 30000
});
const message = proposal.original.copyBytes();
```

```python
intent = Path("examples/sdk/score-proposal-intent.json").read_bytes()
proposal = make_efficient_proposal(before_bytes, after_bytes, intent, zip_limits,
                                   max_inventory_bytes=10000, max_record_bytes=30000,
                                   max_proposal_bytes=10000, max_message_bytes=30000)
message = proposal.original.copy_bytes()
```

El receptor transmite un mensaje y dos catálogos. Tipos de escritura en cada catálogo. `baseInventory.original`y`resultInventory.original`En Python. `base_inventory.original`y`result_inventory.original` Puedes obtener empleo de transferencia. El destinatario puede reutilizar los identificadores de la lista que se mantiene y solicitar los activos deficientes. Una API pública, si se encuentran cambios fuera de la declaración o cambios en los valores protegidos, devolverá el diagnóstico al crear una propuesta.

<a id="テンポが変わる区間を秒数上限と比較する"></a>
## Comparar el ritmo con el límite de los segundos.

En el espacio se utiliza Source Tick. Por favor, envíe el original de los resultados del candidato y el original JSON de la oferta seleccionada. En el siguiente ejemplo, seleccione los puntos de 480 Tick. El primer 480 Tick es de 0.48 segundos y el resto es de 0.24 segundos, por lo que el límite máximo es de 0.72 segundos.[Usar el score.](../../../../examples/sdk/decimal-clocks.candidate.ostf)

```js
const offer = new TextEncoder().encode('{"maxDurationSeconds":0.72}');
const status = compareCandidateSourceDurationLimit(scoreBytes, offer, 50000, { startTick: 480, durationTicks: 960 });
```

```python
status = compare_candidate_source_duration_limit(score_bytes, b'{"maxDurationSeconds":0.72}', 50000,
                                                 start_tick=480, duration_ticks=960)
```

En la misma zona de la canción. `compareDraftVisitDurationLimit`／`compare_draft_visit_duration_limit` Utilice el ID de Plan y el ID de Visit. El ejemplo `reversed` El plan comienza en la zona B rápida, por lo que 480 Tick es de 0.24 segundos desde el inicio del juego.

<a id="音声素材の末尾から03秒を選ぶ"></a>
## Seleccione 0.3 segundos desde el final del activo de voz.

Exemplos fiables `04-portable-dsp.ostfp` Si se traslada a la versión de la producción, `source-audio` Es un sonido de 48.000 Hz y 48.000 frame. De 33,600 hasta el final, será de 14,400 cuadros. A pesar del ritmo de la pista en la que se colocó el activo, el activo es sólo 0.3 segundos en su reloj.

```js
const draft = await migrateOstfpToNativeDraft(originalBytes, limits);
const candidate = await migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
const offer = new TextEncoder().encode('{"maxDurationSeconds":0.3}');
const result = await compareCandidateFrameDurationLimit(candidate.output.copyBytes(), limits, offer, 1000,
  { assetId: "source-audio", startFrame: 33600, frameCount: 14400 });
```

```python
draft = migrate_ostfp_to_native_draft(original_bytes, limits)
candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
result = compare_candidate_frame_duration_limit(
    candidate.output.copy_bytes(), limits, b'{"maxDurationSeconds":0.3}', 1000,
    asset_id="source-audio", start_frame=33600, frame_count=14400)
```

Los resultados de ambos. `within-limit` Y es. El límite original. `0.299999999999999999` Si lo sustituya. `incompatible` será . El ID de la empresa es el ID de los activos en el documento de producción. La identificación del archivo de la parte Manifest es otra referencia.[Las entradas y los valores de espera utilizados en ambos idiomas](../../../../sdk/fixtures/source-frame-limits.json)

<a id="ostfp全体を転送する目録を作る"></a>
## Crea un catálogo que transmite todo el OSTFP

Lea el paquete de 5.4 estándar y obtendrá los pases, longitud y SHA-256 de cada miembro. El historial de producción y el sonido original también se incluyen en el objeto de transferencia. Exemplos fiables `04-portable-dsp.ostfp` Entonces, se unen ocho miembros y dos activos vinculados.

```js
const { project, inventory } = await makeFullProjectInventory(packageBytes, limits, 100000, 300000);
const record = inventory.original.copyBytes(); // 送信するBoundInventory
const score = project.readMember(project.scorePath); // 要求に応じて渡す原本
```

```python
result = make_full_project_inventory(package_bytes, limits, 100000, 300000)
record = result.inventory.original.copy_bytes()
score = result.project.read_member(result.project.score_path)
```

Los dos últimos argumentos son el número máximo de bytes de los registros de transferencia, incluyendo el catálogo y el Base64. Cuando el registro se especifica posteriormente, `inventory.inventoryIdentity`／`inventory.inventory_identity` Yo lo utilizo. Identificar el ZIP original. `project.original.identify()` Puedes obtenerlo. Si la referencia no es resuelta o hay documentos obligatorios desconocidos, se resolverá la causa y se volverá a crear.

<a id="音楽スナップショットを編集の起点にする"></a>
## La canción es un snapshot para la edición.

El ejemplo estándar 10. `contexts/base.ostfp` Es un OSTFP independiente, que incluye el resultado, la producción, la expresión, el DSP y dos activos. En el siguiente ejemplo, lea el ZIP original que se ha incorporado y registra a todos sus miembros como punto de inicio de la edición.

```js
const source = project.readMember("contexts/base.ostfp").copyBytes();
const snapshot = await makeMusicalSnapshotInventory(source, limits, 100000, 300000);
const host = new EfficientCommitHost(snapshot.inventory, 32);
```

```python
source = project.read_member("contexts/base.ostfp").copy_bytes()
snapshot = make_musical_snapshot_inventory(source, limits, 100000, 300000)
host = EfficientCommitHost(snapshot.inventory, 32)
```

Por ejemplo, el proyecto de los padres tiene un historial de generación, por lo que el ZIP de los padres se entrega a esta función. `SDK.UNSUPPORTED_FORMAT` será .

Si comienza a editar desde el estado actual de juego de los padres, primero proyecta a los padres. Los contextos de producción que se han guardado anteriormente y el estado actual de juego pueden ser tratados separadamente.

```js
const result = await projectOstfpMusicalSnapshot(parentBytes, limits);
const { inventory } = await makeMusicalSnapshotInventory(result.snapshot.original.copyBytes(), limits, 100000, 300000);
```

```python
result = project_ostfp_musical_snapshot(parent_bytes, limits)
inventory = make_musical_snapshot_inventory(result.snapshot.original.copy_bytes(), limits, 100000, 300000).inventory
```

El paso que no se proyecta. `omittedMemberPaths`／`omitted_member_paths` Puedes comprobarlo. El antiguo ZIP `result.original` Quedamos en el. En la ruta de los repositorios. `node examples/sdk/musical_snapshot.mjs` Al ejecutar, puede ver los padres de 10 casos fiables, los ZIP generados y los tres identificadores del catálogo que se utilizan para editar.[Ejecutar el muestreo](../../../../examples/sdk/musical_snapshot.mjs)

<a id="許可した素材の一部を返す"></a>
## devolver parte de los activos permitidos.

El usuario que solicita el activo puede leer primero en la parte de host. La siguiente `allowedBlobs` y `allowed_blobs` Es un diccionario que sólo incluye los activos que permiten compartir con este cliente. El SDK tiene un activo completo. `ByteSequence` y lo almacenamos.

```js
const reply = await readBlobRange(requestBytes, "reply-1",
  request => allowedBlobs.get(request.blob.sha256) ?? null,
  { maxBlobBytes: 1048576, maxChunkBytes: 4096, maxMessageBytes: 8192 });
```

```python
reply = read_blob_range(request_bytes, "reply-1",
    lambda request: allowed_blobs.get(request.blob.sha256),
    max_blob_bytes=1048576, max_chunk_bytes=4096, max_message_bytes=8192)
```

La respuesta incluye la línea de bajas entre las zonas solicitadas y su hash. En el caso fijo 08, los primeros 160 bits se devuelven de un puntuación de 746 bits. El SDK combina la longitud de puntuación completa con el SHA-256 antes de copiar la zona de selección.

<a id="生成入力を選び同じファイルで再開する"></a>
## Seleccione la entrada de generación y reiniciar con el mismo archivo.

Una vez que el candidato reciba OSTFP, le dará el ID del contexto de producción elegido en Manifest. Al almacenar el identificador ZIP completo obtenido por primera vez en el registro de creación, se puede detectar la modificación del archivo al reiniciar.

```js
const input = await inspectCandidateGenerationInput(packageBytes, limits, contextId);
const resumed = await inspectCandidateGenerationInput(reopenedBytes, limits, contextId, input.archiveIdentity);
```

```python
input_view = inspect_candidate_generation_input(package_bytes, limits, context_id)
resumed = inspect_candidate_generation_input(reopened_bytes, limits, context_id, input_view.archive_identity)
```

Cuando el éxito `resumed.context` Puedes obtener un documento de trabajo de la misma. El OSTFP original también puede incluir historias. La gama de servicios externos se selecciona por separado por la aplicación.

<a id="保存された代替音源の申告を表示する"></a>
## Mostrar una declaración de fuentes alternativas almacenadas.

5.4 Para mostrar cómo se ha declarado el autor sobre las fuentes alternativas de sonido,`inspectOstfp` que devuelve. `storedRenderers.alternatives` Yo lo utilizo. El Python `stored_renderers.alternatives` Pero todos los elementos. `relationship` y `basis` Tiene el mismo valor. Por ejemplo, `approximation` y `author-declaration` Se puede ver como "el autor se acerca y declara". De hecho, la región está siendo reactivada. `savedRegionIds`En Python `saved_region_ids`y confirmo.

<a id="未知の拡張を含む同梱文書を取り出す"></a>
## Descargar documentos con extensiones desconocidas.

El anfitrión recibió la línea de trabajo de OSTFP y el límite de descarga, y el Manifest. `documents[].path` Dejo que se especifique. El siguiente ejemplo es `expression.json` El paquete que se anuncia. Las líneas de bytes devueltas incluyen la modificación original, el vacío y la extensión desconocida.

```js
const result = await readOstfpDocumentBytes(packageBytes, limits, "expression.json");
const expressionBytes = result.member.copyBytes();
```

```python
result = read_ostfp_document_bytes(package_bytes, limits, "expression.json")
expression_bytes = result.member.copy_bytes()
```

Al cambiar y guardar el resultado, asegúrese de que las referencias en la extensión también siguen la edición. Sólo leyendo los documentos que coinciden con la Declaración y Hash, la confirmación de la dependencia no se completa.[Diagnóstico y API.](API_REFERENCE.md#read-a-declared-ostfp-document)

Comandos para consultar capacidades, verificar DSP sin conexión y probar un anfitrión independiente. [Adopción y aceptación para terceros](../docs/SDK_ADOPTION.md)

<a id="sdkの対応機能を取得する"></a>
## Conocer las funciones de SDK.

Si se obtiene el resultado del examen de distribución,`verification.json` y `implementationProfiles` Al abrir cada JSON registrado en, lea la declaración del edificio antes de iniciar el SDK. La versión de la parte estándar de Score Manifest está en el catálogo de candidatos. `wireVersions` Puedes comprobarlo.[La forma de la distribución.](../docs/RELEASE_POLICY.ja.md)

Al contactar con el SDK instalado, se puede obtener el ID de su implementación, la versión, la dirección de conversión correspondiente y los límites de entrada. El siguiente ejemplo es para los huéspedes que converten un solo Lite y Core.

```js
import { describeCapabilities, inspectImplementationProfile } from "ostf-sdk-development";
const profile = inspectImplementationProfile(describeCapabilities(), 16384);
const offer = profile.offers.find(item => item.id === "standalone-lite");
for (const claim of profile.claims.filter(item => offer?.claimIds.includes(item.id))) {
  console.log(claim.featureIds, claim.limitations);
}
```

```python
from ostf_sdk import describe_capabilities, inspect_implementation_profile
profile = inspect_implementation_profile(describe_capabilities(), 16384)
offer = next(item for item in profile["offers"] if item["id"] == "standalone-lite")
for claim in profile["claims"]:
    if claim["id"] in offer["claimIds"]:
        print(claim["featureIds"], claim["limitations"])
```

Una reducción estricta determina con datos reales si se puede reinstalar y reproducir el contenido del Score original. El anfitrión supera el límite de número de eventos de entradas y de salida en el momento de la conversión, y los resultados fuera del objeto pueden acceder a los puntos de pérdida de los informes de conversión.[SDK API](API_REFERENCE.md)

En la misma foto. `serial-dsp` Si selecciona, obtendrá la versión de DSP portátil correspondiente y el límite de retraso de genes de línea recta. En ambos idiomas de arriba. `standalone-lite` El `serial-dsp` Por favor lo sustituya. El anfitrión `org.ostf.sdk.serial-gain-delay.v1` Si usted puede entender, unir los gráficos de entrada, las tasas de muestra y las límites de buffer para ver el resultado de la API de rendering. Volver a la oferta general. `unknown` Sólo la declaración no permite que se cumpla con las demandas.[El ejemplo de Rendering](../../../../examples/sdk/serial-delay.dsp.json)

<a id="複数のofferから選ぶ"></a>
### Elegir entre varias ofertas.

En la ruta del repositorio, el siguiente ejemplo se ejecuta para declarar la reducción de la Lite fija y su dependencia está disponible. `local-converter` Yo elegiré. Los perfiles de ejemplo son para explicar. Por favor, envíe la línea de bits del perfil que recibe desde el momento de su uso.[Ejemplo que se utiliza.](../../../../examples/sdk/implementation-offers.json)

```python
from pathlib import Path
from ostf_sdk import select_offer

profile = Path("examples/sdk/implementation-offers.json").read_bytes()
request = {"requirements": [{"module": "lite", "family": "OSTF-Lite", "version": "1.0.0",
                             "action": "convert", "featureIds": ["lite.collapse"]}]}
result = select_offer(profile, 16384, request)
print(result["selectedOfferId"])
for assessment in result["assessments"]:
    print(assessment["offerId"], assessment["status"], assessment["findings"])
```

En este caso, solo se ha declarado la oferta. `unknown`El motor externo no está disponible. `unavailable` será . Si todos los candidatos no han recibido una parte de sus demandas, el resultado será `selectedOfferId` y `None` Y es. La declaración original es el resultado. `original` Puedes obtenerlo desde.

<a id="core-を読み原本を別ファイルへ保存する"></a>
## Lea Core y almacenar el original en un archivo diferente.

En el caso de la versión estándar de la ruta, el TypeScript. [SDK README](README.md) Utilice el procedimiento de construcción. En la ruta del repositorio, seleccione el comando de la lengua que utilizas.

```powershell
node examples/sdk/preserve_core.mjs reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-ts.ostf
python examples/sdk/preserve_core.py reference/ostf-5.4.0/examples/02-expanded-song.ostf preserved-py.ostf
```

El ejemplo no muestra la salida existente y muestra el nombre de la canción, la versión y el PPQ en el momento de su éxito. Si es necesario el SHA-256 o su longitud. `original.identify()` Yo lo utilizo. El límite superior de 16 MiB es el límite de prueba de SDK. Limite la cantidad de descargas en las aplicaciones también por parte de los huéspedes que poseen I/O.

<a id="lite-100から候補coreへ楽曲を渡す"></a>
## Descargar la canción de Lite 1.0.0 para el candidato Core

No escribe el código de bar. `null` y se designan. Por ejemplo, `{"name":"A","bars":4,"chords":["C","G",null,null]}` No se crea un evento de código en los últimos 2 bars. Los cuatro elementos que se vuelven estrictamente a Lite. Si no hay código en toda la barra, la salida está `chords` Se descuida de sí mismo.[Introducción a los exámenes de regreso.](../../../../sdk/fixtures/lite-collapse-cases.json)

Mantener el archivo Lite, implantación a Core 5.4.0 fijo, transición al proyecto y la producción de Core candidato. A continuación, un ejemplo de la recopilación de los archivos Lite que se han leído en Python.

```python
from pathlib import Path
from ostf_sdk import (
    convert_core_to_lite, convert_lite_to_core, migrate_core_to_native_draft,
    migrate_draft_core_to_candidate, project_candidate_core_to_baseline,
)

source = Path("reference/ostf-5.4.0/examples/01-song.ostfl.json").read_bytes()
limit = 100_000
fixed = convert_lite_to_core(source, limit, limit, 1000)
draft = migrate_core_to_native_draft(fixed.output.copy_bytes(), limit)
candidate = migrate_draft_core_to_candidate(draft.output.copy_bytes(), limit)
projected = project_candidate_core_to_baseline(candidate.output.copy_bytes(), limit)
lite = convert_core_to_lite(projected.output.copy_bytes(), limit, limit, 1000)
expanded = convert_lite_to_core(lite.output.copy_bytes(), limit, limit, 1000)
assert fixed.original.copy_bytes() == source
assert fixed.output.copy_bytes() == projected.output.copy_bytes() == expanded.output.copy_bytes()
```

Tipos de tipografía en orden. `convertLiteToCore`、`migrateCoreToNativeDraft`、`migrateDraftCoreToCandidate`、`projectCandidateCoreToBaseline`、`convertCoreToLite` El `await` Yo lo hago. Los límites de la parte Lite son el número de bajas de entrada, el número de bajas de salida y el número de eventos. Si se rechaza la conversión de Lite estricta después de regresar a Fixed Core, devolver el diagnóstico al llamador y mantener el resultado original.

<a id="呼び出し側で扱う結果"></a>
## En el caso de que se trate de la llamada.

El resultado de la obtención de Core puede mostrar el nombre de la canción o PPQ en el UI. El error es en TypeScript. `SdkError.diagnostic.code`En Python. `SdkError.diagnostic.code` Utilice para la división.`SDK.RESOURCE_LIMIT` tamaño y profundidad,`SDK.UNSUPPORTED_FORMAT` Se incluyen las versiones y las modalidades de almacenamiento no compatibles. En caso de fracaso, los ingresos que el anfitrión mantiene no cambian.

En el OSTFP `inspectOstfpPrefix` / `inspect_ostfp_prefix` Yo lo utilizo. El resultado es el escudo. `local-header-prefix` Y es. Para la prueba de la vinculación del Manifest y el activo explicado, se utilizan los API del siguiente paquete.

En DAW y plugins, los análisis y I/O se realizan en el lado de tiempo no real, y los límites de tamaño de entrada y las decisiones de salida se colocan en el anfitrión. La operación de conservación es original. `ByteSequence` En el futuro, el proceso de edición se encargará del nuevo original después de la modificación.

[API y diagnóstico.](API_REFERENCE.md) · [OSTF Tools Proyecto de Interoperabilidad](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<a id="ostfpを検査し原本を保存する"></a>
## Verificar el OSTFP y guardar el original.

```powershell
node examples/sdk/inspect_ostfp.mjs reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-ts.ostfp score-ts.ostf
python examples/sdk/inspect_ostfp.py reference/ostf-5.4.0/examples/04-portable-dsp.ostfp preserved-py.ostfp score-py.ostf
```

La salida se limita a los nuevos archivos. Cuando especifica el último punto de salida, solo proyecta el Score y muestra los miembros de archivo perdidos. El SDK `readMember` Se le otorga el pasaporte del Manifest. Ver el activo. `resolveResource` Identificar el tipo de documento y el pasaporte. Python es un caso de sonido. Los anfitriones no utilizan el nombre dentro de ZIP como punto de salida y la parte superior de la lectura también se aplica a los anfitriones.

| Modificación (confianza de no haber sido efectuada) | El resultado esperado. |
|---|---|
| Cambiar sólo el CRC del directorio central. | Fracaso con el header local. |
| con el mismo nombre en otra lista. `Assets/x.wav` y `assets/x.wav` Registro de | Fracaso en un conflicto de letras pequeñas |
| Los miembros definidos y el CRC están válidos, pero sólo los activos de Manifest SHA-256 no coinciden. | `SDK.INVALID_MANIFEST` |
| Identificación de recursos en un documento que no existe en un activo existente. | `SDK.INVALID_MANIFEST` |
| Mantener un documento de asistencia inapropiado adicional válido. | Se puede obtener tanto el original como los miembros objeto, y el pasaporte se encuentra en la lista de documentos no transparentes. |
| La canción principal lyrics Modificar el ID del documento en un ID no definido | El Scoped Validator. `SDK.UNRESOLVED_RESOURCE` Devolveré |

<a id="m1-の確認ケース実行前の期待値"></a>
## Fase de confirmación de M1 (valor de espera antes de la ejecución)

| Entrada | Valor de expectativas |
|---|---|
| Versión Física `examples/02-expanded-song.ostf` | El nombre de la canción `A path into the chorus`PPQ 960, la columna de bytes almacenada es la misma que la entrada. |
| Añadir la modificación inmediatamente después del mismo documento. | La información de la canción es la misma. En la barra de bajas almacenadas se añaden modificaciones. |
| En el mismo objeto. `"title"` y `"ti\u0074le"` Declaración de | `SDK.DUPLICATE_KEY` |
| `ppq` El `960.00000000000001` sustituye | `SDK.NUMBER_RANGE` |
| `version` El `6.0.0` sustituye | `SDK.UNSUPPORTED_FORMAT` |
| Versión Física `examples/03-musical-expression.ostfp` | Los dos primeros registros son de prueba. No se puede determinar la integridad de Manifest o de los activos. |
| El primero `mimetype` Substituir el método de compresión 8. | `SDK.INVALID_PACKAGE_HEADER` |

<a id="データディスクリプタの確認用入力未実行"></a>
## Introducción de los datos de la pantalla de datos (no se ejecuta)

Los siguientes ejemplos crean un pequeño OSTFP almacenado en la salida sin escudo. La opción ZIP64 proporciona a los miembros de los resultados una expresión de tamaño local y un discípulo de 64 bits. Este ejemplo se crea por la unidad de miembro ZIP64.

~~~powershell
python examples/sdk/author_ostfp_descriptor.py descriptor32.ostfp
python examples/sdk/author_ostfp_descriptor.py --zip64-member descriptor64.ostfp
~~~

En el ejemplo inspect_ostfp existente, se supone que los resultados de ambas entradas son los mismos y que todos los bajos del ZIP original se mantengan en cada copia. En otro caso de confirmación, los discriptores de 32 bits sin firma son 12 bits, los 64 bits son 20 bits y se distingue si el CRC coincide con el valor de la firma. Si el tamaño y el CRC no coinciden con el directorio central, se espera que SDK.INVALID_PACKAGE_HEADER.

<a id="manifestと既知の補助文書の確認例未実行"></a>
## Manifest y documentos de asistencia conocidos (no se ejecutan)

Se puede almacenar un muestro de Lite fija 5.4.0 como un documento adicional independiente del Score existente.

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --lite-supplement reference/ostf-5.4.0/examples/01-song.ostfl.json lite-supplement.ostfp
~~~

El valor esperado es que los identificadores de Manifest y Lite coincidan, y que el source.ostfl aparece en la lista de documentos no transparentes y que los miembros que se leen son las mismas líneas de bajos que se entran. Al cambiar la entrada adicional a 02-expanded-song.ostf, el SHA-256 de Manifest generado se ajusta a su entrada, pero se espera que SDK.INVALID_MANIFEST sea diferente debido a los identificadores de formato de la realidad. En el caso de que se añade una llave fuera de la declaración inmediata al Manifest, se espera el mismo error y los valores añadidos en el objeto de extensiones están sujetos a la conservación original.

<a id="unicodeパスの確認例未実行"></a>
## Unicode pasaporte de verificación (no se ejecuta)

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --score-path '楽譜/曲.ostf' unicode-score.ostfp
~~~

En un entorno que puede ser regulado con Unicode 15.0 y posterior, se espera que el resultado de la lectura de los pases de puntuación muestren el espectáculo/la canción.ostf. En el ejemplo de un test de comparación, los nombres no NFC que se compone de un acento de e y un enlace de la forma de descomposición se derivan cuando ambos estraße.wav y STRASSE.wav se colocan en el mismo directorio. Si cambias las letras de los grandes y pequeños de los manifestos, la total coincidencia con el nombre ZIP se pierde.

<a id="未束縛リソースの確認例未実行"></a>
## Exemplos de respuestas no vinculadas (no se ejecutan)

~~~powershell
python examples/sdk/author_ostfp_descriptor.py --unbound-resource unbound-resource.ostfp
~~~

Si entregas este archivo al caso de uso de inspect_ostfp de ambos SDK, se espera que el demo-audio declarado en el Score esté en la lista no vinculada. Debido a que no hay una vinculación expresa, resolveResource / resolve_resource puede devolver SDK.UNRESOLVED_RESOURCE y guardar el ZIP original. Si se ha hecho o circular la dependencia de la fuente de reproducción como un ID no declarado, esperamos SDK.INVALID_MANIFEST.

<a id="expressionとportable-dspの素材参照未実行"></a>
## Ver los activos de Expression y Portable DSP (no se ejecuta)

Cuando se transmite la versión fija de examples/04-portable-dsp.ostfp a inspect_ostfp, se espera que el factor externo FIR y la ubicación de referencia de la muestra de Production aparezcan en resourceUses. En las entradas que eliminan la vinculación de los activos solo para confirmar, se espera unbound, y en las entradas que eliminan la vinculación de los activos solo, se espera un error-kind en las entradas que cambian la declaración de los factores a diferentes tipos. Se evalúa por separado cuáles gráficos se reproducen de hecho en el paquete original.

<a id="dsp素材メタデータの確認例未実行"></a>
## Exemplos de verificación de los metadatos de DSP asset (no se ejecuta)

El ejemplo de inspect_ostfp muestra una lista de ID gráfico y metadataIssues (en la referencia de recursos de Python, metadata_issues) para cada referencia. Para verificar el activo directo, limitar la lista de referencias dspGraphId / dsp_graph_id con un ID gráfico previamente confirmado.

| La combinación de referencias y activos. | Los resultados de los metadatos esperados. |
|---|---|
| 3 factores, 16 bajos de la declaración de activos, Manifest conecta. | Coeficiente de longitud. El estado de vinculación es bound. |
| gráfico de 48 kHz, Production asset 44.1 kHz | Rata de muestra |
| Comparte las cosas en IR para especificar el activo estero. | Canales de audio |
| Total de activo 1000, comienzo 900, longitud 100 | No hay discrepancias entre las zonas. |
| El mismo activo en el largo 101 | Rango de fuentes |

Los valores de muestra reales, la limitación de los factores y la reproductividad del activo sonoro no están incluidos en este rango de confirmación.

<a id="productionの選択とdspグラフの確認例未実行"></a>
## Selección de Producción y ejemplos de confirmación de gráficos DSP (no se ejecuta)

En el ejemplo de inspect_ostfp, si se lee la versión fija de examples/04-portable-dsp.ostfp, se supone que el dispositivo de selección portable de DeviceDependencies mostrará un ID gráfico, un nodo de salida y una referencia a todos los activos.

| Entrada | Valor de expectativas |
|---|---|
| Título de la etiqueta: True, Bypass | Mantenerse en referencia a los activos en el gráfico seleccionado. |
| Actividad: Falso | Disabled, procesamiento de activos referencia es vacío |
| Añadir nodo de activos no conectados en el gráfico de opciones. | Si no se incluye en los antepasados de la salida, los activos permanecerán en referencia. |
| Conectación doble a la salida del gráfico. | Invalidación de conexiones |
| Ventanas de fuente [100,200], gate-loop [150,201) | Rango de muestra-loop |

El SDK muestra una elección estática. La reproducción de la voz y la evaluación de las opciones a tiempo requieren un tratamiento separado.

<a id="dsp接続の確認例未実行"></a>
## Configuración de la conexión DSP (no se ejecuta)

En el portableDeviceDependencies de inspect_ostfp existente, vea el estado del gráfico de selección.

| Cambios en el gráfico de elección. | Valor de expectativas |
|---|---|
| Conectar la fuente de control escalera de un canal a la salida de gain de audio en | Invalidación de conexiones |
| El ganancio es obligatorio para descuidarse, o el factor arbitrario sólo no se conecta. | La primera es conectividad invalid. Si el último está en funcionamiento, se mapped |
| Los nódulos que no están conectados a la salida hacen un ciclo instantáneo entre sí. | Ciclo instantáneo |
| El retraso de un marco válido pasa por el mismo retorno. | Si lo demás funciona mapped. |
| Retorno delayFrames = 0 | Invalidación de conexiones |

El mapped de este test representa el rango de selecciones, conexiones y rondas instantáneas. Los resultados y condiciones de ejecución de la parte del activo se verifican individualmente.

<a id="productionサイドチェーンの確認例未実行"></a>
## Exemplos de confirmación de la cadena lateral de producción (no se ejecuta)

Los ejemplos de uso existentes de inspect_ostfp muestran los resultados de routing en el portableDeviceDependencies de cada dispositivo.

| Entrada | Valor de expectativas |
|---|---|
| Póngase el gráfico de efecto de las cosas en el slot DeviceIds de Stereo. | slot-width-mismatch |
| Incluir el dispositivo en varios dispositivos. | Conexión ambigua |
| Conexión de otros monocanales no-master a los portos obligatorios de objetos activados | La conexión está mapped y el puerto objetivo no aparece en la lista de deficiencias. |
| Desactivar la misma línea. | La conexión está desactivada y el port obligatorio se muestra en la lista de deficiencias. |
| Steroides en el puerto necesario. | Width-mismatch, el port obligatorio del objeto aparece en la lista de escasez |
| Es necesario que el nombre de la puerta no sea etiquetado por la línea. | Portos desconocidos |
| Se trata de dos portas que se conectan a la misma. | duplicate-target, los portos obligatorios del objeto aparecen en la lista de escasez. |
| Desconectar la cadena lateral arbitraria. | No obstante, la falta de portas es necesaria. |

El mapped es un mapped, pero los activos no resolvidos y las condiciones de señal real se verifican por separado.

<a id="productionのルーティング確認例未実行"></a>
## Proyecto de verificación de la ruta de producción (no realizado)

El ejemplo de uso de inspect_ostfp se extiende por productionRouting. Si no hay producción, es nulo. En los edges y issues de los informes se pueden ver los puntos de problemas en la declaración y en el documento que se ha resuelto.

| Declaración | Valor de expectativas |
|---|---|
| Track → bus → master, circulación o sin referencia | No detectado |
| Track → Bus de salida y Bus → Track de efecto en la cadena lateral | Detectado . Si desactivas la cadena lateral, el resultado en el gráfico de declaración es el mismo. |
| Transmitir desde la pista a un canal no anunciado. No hay otro círculo. | Unknown-channel y indeterminado |
| Los dispositivos de cadena lateral pertenecen a varios canales. | Invalid-sidechain objetivo No hay canal objetivo, no hay otro círculo indeterminado. |

Estos son los resultados de la declaración. Para determinar el recorrido de reproducción y la disponibilidad real de los señales, se requiere un examen adicional de la selección del dispositivo, el estado del tiempo y el activo.

<a id="保存時audio-region選択の確認例未実行"></a>
## Exemplos de confirmación de la selección de Audio Region durante el almacenamiento (no se ejecuta)

El uso de inspect_ostfp extiende el playback. Puedes ver el rango de activos de fuente directa para la elección de tiempo de almacenamiento junto con los activos DSP en la elección de portableDeviceDependencies.

| Declaración | Valor de expectativas |
|---|---|
| Candidato de la Muta. | Candidato / no requerido |
| ActivCompId no ha sido mutado por la salida de realidad. | Seleccionados por Comp. Examinar el uso de la fuente, el alcance del marco y la vinculación. |
| ActivCompId se mutió en un grupo de null. | Inactivos / no necesarios |
| Salva la salida de comp no opcional. | Conflicto / Conflicto de selección |
| La región seleccionada supera un marco del final del activo. | Rango de fuentes |

Este informe utiliza el valor de conservación. Las condiciones de reproducción, incluidas las opciones Visit Live y la automatización, son las tareas futuras.

<a id="保持レンダーと装置状態の確認例未実行"></a>
## Confirmando el estado del rendidor y el dispositivo (no se ejecuta)

Si lea la versión fija de examples/05-dsp-fallback.ostfp con el ejemplo de uso de inspect_ostfp, se supone que los estoredRenderers muestran un sonido alternativo y una conexión entre la región.

| Declaración | Valor de expectativas |
|---|---|
| La opción native está vinculada con un dispositivo válido y ver pluginState | El estado está limitado, incluido en la condición de la elección de la hora de almacenamiento |
| El dispositivo que tiene el mismo estado puede ser portátil. | No se puede rescatar el estado, pero no se puede rescatar la condición de Native en el momento de la conservación. |
| El sonido alternativo está ligado, y la Región se encuentra en el mute. | El sonido es bound, y el red de rescate es vacío. |
| Los registros alternativos y las referencias de la Región indican los activos separados. | Región-Activo-Mismatch |
| El límite de la línea de declaración de los terminales de Tick supera el límite total seguro. | Rango de cobertura invalida |

Las comparaciones están sujetas a declaraciones y vinculaciones y no sustituyen la reproducción ni el signo original.

<a id="有限visitの音声comp確認例未実行"></a>
## Exemplos de verificación de comp de voz de Limited Visit (no se ejecuta)

Además de los resultados de la verificación antes de la visita, especifica el conocido Plan ID y Visit ID. El tercer argumento es el límite superior de la cruzada.

~~~javascript
const visit = pkg.inspectAudioVisit("plan.example", "visit.example", 10000);
console.log(visit.groups, visit.slices);
~~~

~~~python
visit = package.inspect_audio_visit("plan.example", "visit.example", 10_000)
print(visit.groups, visit.slices)
~~~

En la entrada de confirmación con el Plan/Visit correspondiente, si Visit selecciona [0,100) y [200,300] y Región está normalmente en [80,220, se espera que dos zonas de fuente Tick entre [80,100) y [200,220]. Cuando no hay escritura en Comp, se utiliza la opción de tiempo de almacenamiento y no se selecciona la salida del grupo en el null exhaustivo y no se añade ninguna Región candidato. Si se extiende el límite máximo de la cruzada, se espera que SDK.RESOURCE_LIMIT.

<a id="自由ライブ起動のcomp選択例未実行"></a>
## Opciones de Comp para el lanzamiento en directo libre (no se ejecuta)

Si el grupo de destino anuncia A y B en esta orden en modo de ciclo, el número de inicio de 0 comienza 2 vuelve a A.

~~~javascript
const selected = pkg.inspectLiveAudioComp("group.example", { launchIndex: 2 });
console.log(selected.compId, selected.regionIds);
~~~

~~~python
selected = package.inspect_live_audio_comp("group.example", launch_index=2)
print(selected.comp_id, selected.region_ids)
~~~

En el manual, seleccione Null/None y no sonora. En random/weighted, el valor de selección del anfitrión se transmite en unitDraw/unit_draw. Las opciones dinámicas que no transmiten valor regresan a la opción de tiempo de almacenamiento con motivo. Este ejemplo no devuelve los resultados de la selección, ni cambia el mute de la Región al comenzar la reproducción o al almacenar.

<a id="visit境界と音声位相の確認例未実行"></a>
## Exemplos de verificación de los límites de visita y la posición de voz (no se ejecuta)

En los segmentos de inspectAudioVisit / inspect_audio_visit, el inicio en Visit comienza con 0. Si [100,200] viene inmediatamente después de la fuente [0,100], se espera que [200,300] viene continuo. En la segunda parte de la zona, el comienzo es de 100.

La longitud de 1920 Tick, 11025 Frame y el Frame de inicio 0 se lea desde 960 Tick en el camino, la molécula de inicio de la fase es "10584000", el submarino es "1920" y la posición ideal es 5512.5 Frame. También se mantiene el 960 Tick para la Región original. En native se muestran las ventanas de marco originales, y la posición de marco real requiere la acumulación del ritmo de la fuente.

<a id="nativeモードのソース位相未実行"></a>
## Native Mode (no está en funcionamiento)

En PPQ 960, 120 BPM, 48000 Hz, desde el comienzo de la Región se espera que la posición de fuente de 960 Tick sea "24000" / "1". Si la ventana del marco de declaración de la región es [0,24000), el slice de esta posición es exhausted-at-entry. Si hay un cambio de ritmo en el camino, las zonas que Visit ha perdido desde el comienzo de la Región hasta el slice también se acumulan en el BPM original.

Si no existe un ritmo en el comienzo de la región, esperamos un error. MaxChecks incluye, además de las diferencias tradicionales, el cálculo de la zona de ritmo. Este resultado es en la posición de la declaración y no verifica la longitud total del activo decodido.

<a id="productionオートメーションの確認例未実行"></a>
## Exemplos de confirmación de la automatización de producción (no se ejecuta)

~~~javascript
const values = pkg.inspectProductionAutomation(960);
~~~

~~~python
values = package.inspect_production_automation(960)
~~~

Por ejemplo, si el punto inicial es de 960 a 6, si el punto estático es de 12 y si el punto estático es de 960, si el punto estático es de 960, si el punto estático es de 960. El punto posterior es 0 en Tick 1920 y el linear en Tick 1440. Los parámetros del dispositivo opaco antes del punto son unresolved-baseline y la automatización del terminal de la región es outside-region. Aunque la visita no pasa por el punto medio, se requiere un valor de todo el antiguo tren.

<a id="指定tickの再生前提未実行"></a>
## Predición de reproducción del Tick especificado (no se ejecuta)

~~~javascript
const snapshot = pkg.inspectPlaybackAt(960);
~~~

~~~python
snapshot = package.inspect_playback_at(960)
~~~

Si el mute de la Región ordinaria se desmarca con Tick 960, se espera que el Tick haga un examen directo del activo de la fuente. Los canales mute se mueven. Se espera que el dispositivo esté activado en Tick 960 y que, incluso durante el bipas, la referencia de activo del gráfico portátil seleccionado permanezca como una condición necesaria. El paquete original y los valores de almacenamiento no se cambian.

<a id="指定tickの経路条件の確認例未実行"></a>
## Exemplos de confirmación de las condiciones de ruta de Tick especificados (no se ejecuta)

Véase el itinerario de inspectPlaybackAt / inspect_playback_at. Si el canal de transmisión es mutado, la salida y el sendos son mutados. En el Tick, que se ha falseado con la automatización de Sendenabled es disabled. Si el slot y el puerto de destino se han resuelto y el dispositivo de destino está en la cadena lateral portable, se espera que el mensaje sea mutado o pasado, si el mensaje es falso, se espera que el mensaje sea mutado y si el mensaje es real. La cadena lateral no contribuye a masterPathChannelIds. Si hay un círculo o una deficiencia en el gráfico de declaración, la lista es nula.

<a id="solosolosafeの確認例未実行"></a>
## Exemplos de confirmación de Solo/SoloSafe (no se ejecuta)

Véase el routing.solo en inspectPlaybackAt / inspect_playback_at. Si el único send que conecta a un solo bus se deshabilita en Tick 960, la fuente se excluirá de la opción de Tick 960 sin su propio solo/soloSafe. Sólo el bus de soloSafe no puede elegir otra fuente superior. Las fuentes solo mutadas permanecen en la lista de opciones, pero no se encuentran en la ruta principal. La cadena lateral que pasa por las condiciones no aparece en el eligibleSidechainIds si la corriente superior no está seleccionada.

<a id="有限visitの指定tickの確認例未実行"></a>
## Exemplos de confirmación de los Tick especificados para Limited Visit (no se ejecuta)

~~~javascript
const snapshot = pkg.inspectVisitPlayback("plan.example", "visit.example", 100, 10000);
~~~

~~~python
snapshot = package.inspect_visit_playback("plan.example", "visit.example", 100, 10_000)
~~~

Si se compone de la fuente [0,100) y [200,300), Visit relativo Tick 100 se refiere a la fuente Tick 200 entre la segunda zona. No se utilizan los valores de Visit antes del punto y evalúan la automatización de la fuente Tick 200. En la parte superior de la entrada de comp se muestra un punto de punta de un Tick. En caso de ruido claro, no se requiere la salida de gestión y se aplican reglas de mute independientes a las Regiones Generales. La especificación del terminal de Visit se espera en SDK.INVALID_ARGUMENT.

<a id="有限visitのcore-track入力未実行"></a>
## Introducción del Cor Track de Limited Visit (no se ejecuta)

Véase los scoreTracks / score_tracks en inspectVisitPlayback / inspect_visit_playback.

| Entrada | Valor de expectativas |
|---|---|
| Track.enabled se ha perdido y muestra que la parte está fijada | Enabled es true, fixed-input, y la fuente de la política de implementación es parte |
| Track.enabled es false y hay una región de audio independiente del mismo canal de producción. | La parte central es track-disabled. La región se aprecia por su propia elección y muto. |
| No se especifica el plan. | No especificado |
| Parte abierta | Requisitos de realización |
| No hay canales de producción que soportan Core Track. | Canal Id y la bandera de la ruta son null, el estado de Core sigue reportando |

Esta lista es el requisito de entrada de la unidad de seguimiento. No incluye pronósticos de Notas reales ni operaciones de rendering de los huéspedes.

<a id="fixed-visitのゲート確認例未実行"></a>
## Configuración de la puerta de la visita fija (no se ejecuta)

Véase los eventos / eventos fixed en inspectVisitPlayback / inspect_visit_playback. En las fuentes [0,100], [100,200], [300,400] se pronuncia 90 y termina 350 notas esperan en la fuente 100, onset:false, termina 200 ycut:true. No se repiten las notas originales en la fuente 300. Si la fuente 100 tiene una referencia MIDI que se refiere a la misma nota, se espera que sea target-active y, después de cortar, se espera que sea target-not-active.

Si el Comp al tiempo de almacenamiento es A y el Plan/Visit especificado selecciona B, solo el Clip de salida integrado de B es la entrada dentro del grupo. La bandera se mantiene durante el tiempo de conservación de B. Si el null es claro, todos los candidatos y resultados del grupo serán excluidos de la entrada. En caso de que se descuida el texto, se utilizará la fuente A.

Configuración de Clip Choice (no se ejecuta). Si el candidato A muestra Clip 1, 2 y el candidato B muestra Clip 2, 3 y el grupo actual selecciona B, solo los Clip 2, 3 que son válidos en el momento de la conservación serán objeto de pronóstico dentro del candidato. Si la opción es null, se excluyen los tres, y los clips activos fuera del grupo pueden seguir siendo visualizados.

Exemplos de confirmación del estado inicial de MIDI externo (no se ejecuta). Si la zona de fuente de Visit es [0,100), [200,300], [300,400] y el CC sin referencia nota en el clip válido está en la fuente 150, los datos de fuente 200 y 300 devuelven alertas que muestran la entrada 200 y el evento 150. Los cambios de programa registrados en la fuente 200 aparecen en la lista de eventos de la fuente 200. Los canales perdidos son null.

El recorrido de la ruta (no se realiza). Track es `busId:"synth"`、`mode:"singleChannel"`、`channel:3` Tiene y tiene los documentos. `synth` En caso de que haya un canal, el alerta de CC que ha perdido el canal `channel:null` y,`busStatus:"resolved"`、`effectiveChannel:3` Devolveremos el. En el mismo número de canal, el autobús es diferente. Si no hay autobús, `missing` Devolveremos el.

El orden de entrada (no se realiza). La misma entrada Tick, el mismo canal de autobús resuelto CC 0 y Program Change, CC `order` El programa se cambia y el programa se cambia. `order` Si uno es uno, ambos son clave. `tied-key` Devolveremos el. Si el programa cambia dos, los dos. `unique-key` será . Incluso si se ha visto un punto de conexión de serie, el diagnóstico de entrada se refiere al primer Tick entre las zonas de serie.

El valor de la entrada se confirma (no se realiza). En la entrada del mismo canal de autobús solucionado, CC 7 registra el valor 80 en orden 1 y el valor 96 en orden 2, CC 7 `explicit` Devuelve el 96. En la orden 2 se puede registrar un CC 7 más. `tied-key` El valor es nulo. Si el CC 11 no está registrado, la línea de CC 11 no aparece. En la lista de valores de Program Change se incluye el número de programa.

El Banco de la Unión Europea (en inglés: Bank of America) es un banco que no está en marcha. En la misma entrada Tick y el mismo canal de autobús, CC 0 tiene un valor en orden 1, 5 , CC 32 tiene un valor en orden 2, 9 y Program Change tiene un valor en orden 3, el banco correspondiente tiene un valor superior 5 y un valor inferior 9. `explicit` y lo devuelvo. Si el CC 32 se descuida `missing-bank`En el caso de que el programa cambie en el mismo orden 3. `ambiguous-order` Y es.

Reproducción de Clip (no se ha realizado). Las [0,100] y [100,200] de la misma Take se admiten para estar en el lado. Si se cambia a [99,200), el mismo Take comete un error repetido, pero puede ser guardado como candidato para otro Take. Cuando un grupo es [0,200] en el mismo seguimiento, el clip [190,210) fuera del grupo se repite por error.

Los padres y los anillos (no se han hecho). El grupo [80,120) se cruza con la sección [0,100), por lo que se puede designar como ancar. [120,200] Se trata de un error de visualización. A→B→C del mismo grupo es válido, pero si se añade un ciclo de C→A o se especifica un ID de Take de otro grupo como padres, se espera que se produzca un error de visualización.

En el caso de que no se haya escrito (no se ha escrito). Si el grupo de seguimiento fijo [100,200] selecciona Visit [0,100) y [200,300) en un Plan diferente, el texto superior es un error de visualización porque no se cruza con el grupo. Si Visit selecciona [190,210) y especifica el Comp local o un null explícito, se supone que pasará por el examen de referencia.

Exemplos de confirmación de la producción (no se ha realizado). Si el grupo de Audio Take está en [100,200] y el Visit que se ve es [0,100], se verifica la inscripción de la parte superior almacenada en otro Visit. Si el Visit selecciona [150, 180] y especifica el mismo ID de Comp para el mismo Grupo de Audio Take, se espera que se haga un examen de referencia. Si no existe un Comp ID o dos de los mismos plan/visit, se espera que se produzca un error de visualización.

Exemplos de confirmación de los ancares y los padres de Audio Take Group (no se ejecuta). Los grupos de [100, 200] pueden ancar la sección de [150, 220]. Se puede cambiar la sección a [200, 220] porque es un error de visualización. Se puede indicar B a los padres de Take A del mismo grupo y se puede indicar B a los padres de B en A es un error de ciclo.

Exemplos de verificación del mapa Audio Comp (no se ejecuta). En el grupo de [100,200] si el candidato de Take T es Región R [120,180], se espera que los mapas de edición de la [100,120], T/R [120,180] y la [180,200] pasen por el examen de zona. En el caso de que el final de la fuente sea 181, el error de visualización supera el rango de R.

Exemplos de confirmación de la transacción (no se ejecuta). Si el Tick se convierte de A a B en 150 y ambos candidatos cubren [140,160] en su conjunto, la ventana [140,160) se espera que pase el examen del punto de conexión y el alcance del candidato. Cuando la ventana [150, 160] se vuelve el punto de conexión es un error de visualización.`equalPower` Si se usa, el modo de salida. `rendered` Necesito de ello.

El hecho de que se haya realizado el FID (no se ha realizado).`regions` En el caso de que la ventana de declaración [140,160] y la región de salida [100,160) y [140,200] se `fadeOutTicks` Y el último. `fadeInTicks` En 20 casos, se espera que se realice un examen de repetición. Si uno de los 19 o no tiene una declaración que responda, es un error de referencia.

El valor de la acta (no se realiza). En la Región del candidato de 60 Tick de longitud, el FedIn 20 Out 40 es permitido y el Out 41 será un error de visualización. Si el número de cuadros de declaración de un activo es de 48.000, el inicio de 47.000 y la longitud de 1000 son admitidos, y la longitud de 1001 es un error de referencia.

La confirmación de los claves (no se ha realizado). Inicio Frame 0 1000 Frame. `fit` Cuando el candidato ocupa [0,100] y se extiende [20,60] con el mismo activo y la misma política de puntuación, comienza con 200 y 400. `exact` Esperamos a usted. Cuando se comienza con 200 y se vuelve 1000, la tasa cambia. `differs` Esperamos a usted.

El número de extremos y los genes (no se ejecutan). En el primer capítulo, se ha atribuido el 0 a 100 en [0,3]. `fit` Cuando se cortan los [1,2) de los candidatos, el comienzo y final ideales son los 100/3 y 200/3 cada uno. El candidato `gainDb` Si la potencia es de 2 a 3 `gainStatus:"differs"` Será el ser. Los valores girados no se vuelven automáticamente de los resultados de la lectura.

La confirmación de los fíos (no se ha realizado). Si el candidato es [0,100] y el FedIn es 20 Tick, cortar [0,40] para mantener el FedIn 20. `fadeStatus:"exact"`En el caso de que se produzca una nueva fideina [20, 40] `differs`En el caso de que se despliece de la fide original. `unrepresentable` Esperamos a usted.

El caso de Audio Take (no se ha realizado). Los candidatos [100, 130] y [130, 160) serán admitidos con el mismo Take. [129,160] Se cambia en el mismo error de repetición dentro del mismo Take. Si el grupo tiene una Región [190,210) que no pertenece al canal de [100,200], se espera que se produzca un error de visualización a pesar de la ausencia de mute. La misma zona de los diferentes canales está fuera del objeto de este examen.

El historial de la elección (no se ha realizado). Descargar el Comp `old` El historial. `sequence:2` Mantenerlo en,`sequence:5` en `compId:null` Puedes registrarlo.`old` El `liveSelection` y `cycle` Además de los candidatos o devolver la orden del historial a 5 a 2, es un error de visualización. En Limited Visit se utiliza la opción de Visit especificada.

Identificar el grupo y seleccionar el tiempo de almacenamiento (no se ejecuta). El mismo ID de Core Take Group es un error duplicado.`open` En el tracto. `activeCompId` Si no existe dentro del grupo, también se espera que se cometa un error. El grupo de audio Take, que posee el canal de autobús de Production, no ha sido elegido y sin sonido. `invalid-take-group-channel` Objetivo de diagnóstico.

Validator (no se ha realizado) El segundo grupo de Core comparte su ID con el primero y el segundo. `activeCompId` Si no existe en el grupo,`validateCoreTakeGroups` / `validate_core_take_groups` y `/takeGroups/1/id` en `duplicate-id`、`/takeGroups/1/activeCompId` en `unresolved-active-comp` Creo que lo devuelve.

Exemplos de confirmación del paquete Validator (no se ejecuta). El primer documento de producción en Audio Take Group. `activeCompId` Si no lo hacemos, el documento de los miembros del Manifest. `/audioTakeGroups/0/activeCompId` Tener el `missing-active-comp` Creo que lo devuelve. Un paquete sin documentación de producción. `productionPresent:false`y Python `production_present`y lo distinguimos.

El audio visit (no está disponible) Si se indica el segundo texto superior del grupo principal en Visit, la zona de fuente y la lista de secciones se especifican simultáneamente, el documento de producción `/audioTakeGroups/0/visitSelections/1/visitId` en `invalid-visit-source` Creo que lo devuelve.

Política y historias de verificación en vivo (no se ejecuta). Si el segundo candidato en vivo del primer grupo core Take indica el mismo comp que el primero,`/takeGroups/0/liveSelection/candidates/1/compId` en `duplicate-live-comp` Creo que lo devuelve. Si la segunda secuencia se reduce,`/takeGroups/0/takeSelectionHistory/1/sequence` en `invalid-history-sequence` Devolveremos el.

Configuración de Validator de Section Anker y Padre Take (no se ejecuta). Si el grupo principal especifica una sección que no existe, el Core `/takeGroups/0/sectionId` en `unresolved-section-anchor` Creo que lo devuelve. Si tomas A→B→A en esta orden, cierra el ciclo de B. `/takeGroups/0/takes/1/parentTakeId` en `cyclic-parent-take` Devolveremos el.

Configuración de Validator entre las zonas (no se ejecuta). Si se especifica un Clip candidato de [0,100) y [99,200) en el primer Core Take, el candidato posterior `/takeGroups/0/takes/0/clipIds/1` en `overlapping-take-candidates` Creo que lo devuelve. Se permite la repetición entre los candidatos de otra Take.

Exemplos de verificación de Validator en el mapa Comp (no se ejecuta). Si el grupo [0,200] contiene [0,80) y [90,200] en el segundo espacio, `/takeGroups/0/comps/0/compRegions/1/startTick` en `comp-map-gap` Creo que lo devuelve. Si la misma zona se refiere a un candidato diferente,`clipId` en `unresolved-comp-source` También lo devuelvo.

Validator de salida verificación (no se ejecuta). Se encuentra en la zona de fuente de comp. `outputClipIds` Si es vacío,`/takeGroups/0/comps/0/outputClipIds` en `comp-output-presence` Creo que lo devuelve. No se ha seleccionado el clip de salida de Comp. `enabled:true` En el caso de que se trate de una fuente. `saved-material-flag` Devolveremos el.

Validator de la nota (no se ejecuta). Si el candidato salva dos veces el enlace a la entrada de la nota A de la nota S, el segundo `noteLinks` En el tema `duplicate-comp-note-link` Creo que lo devuelve. Cuando la puerta de salida activa [80,101) se cruza a [100,200] sin sonido, el Clip de salida se refiere a la nota correspondiente `comp-note-in-silence` Devolveremos el.

Configuración de Validator en Audio Comp (no se ejecuta). Si la ventana [140,160] tiene 19 Tick,`/audioTakeGroups/0/comps/0/transitions/0` en `transition-fade-mismatch` Creo que lo devuelve.

Validator en el ámbito de los activos (no se ejecuta). Si en la primera Región administrada se especificó un FedIn 20 Out 41 para una longitud de 60 Tick,`/audioRegions/0/fadeOutTicks` en `region-fade-total` Creo que lo devuelve. Si el número de marcados de la declaración del activo supera `/sourceFrameCount` en `region-frame-window-outside-asset` Devolveremos el.

Si el gen original es de -3 dB, y el gen de la Región de salida 2 es de -2 dB, se espera que el diagnóstico `/audioRegions/2/gainDb` y `crop-gain-differs` Y es. Las diferencias entre los dos clichés son las de CLI. `cropCheck.idealFrameRange` Puedes comprobarlo. El SDK de Python. `crop_check.ideal_frame_range` Acceso al inicio y fin.[Se asignan 100 cuadros a 3 Tick para la entrada y la salida.](../examples/sdk/validator-diagnostics.ja.md#音声compの端数フレームを確認する)

El texto de la visita de Core Visit (no se ha realizado). En el primer capítulo de la lista no hay un plan,`/takeGroups/0/visitSelections/0/performancePlanId` en `unresolved-finite-visit` Creo que lo devuelve. El plan existe, y sólo el visado no existe. `/visitId` Te lo mostraré.

Configuración de Clip Choice (no se ejecuta). Si el candidato no está presente en el grupo actual,`/clipChoices/groups/0/selectedCandidateId` en `unresolved-clip-choice-selection` Devolveremos el. Se admite que varios candidatos en el mismo grupo compartan un clip y se ha visto un clip bajo control de Take Group. `clip-choice-take-conflict` Devolveremos el.

El caso de la confesión (no se ha realizado). de la actual `clipChoices.dependencies.refs[0]` Si no existe un trayecto,`/clipChoices/dependencies/refs/0/id` en `unresolved-clip-choice-dependency` Devolveremos el. Si los mismos datos se encuentran en Stale, se mantiene la referencia y no se da diagnóstico de falta. El formato de descripción de la referencia y la repetición del mismo conjunto se verifican sin importar el estado.

Exemplos de confirmación de Harmonía y Lyrics (no se ejecuta). Dependencia de la actualidad. `type:"chord"` y `id:"c1"` nombrar a ellos,`harmony.chords` en `c1` Si hay uno, lo resolveremos. de lyrics `type:"lyricUnit"` Pero `lyrics.units` Si no se indica el ID. `unresolved-clip-choice-dependency` Creo que lo devuelve. Aunque el mismo ID existe en diferentes tipos, no se utiliza para resolver ese referente.

La información de la identificación y el activo (no se ejecuta).`type:"resource"` Es el core. `resources` Ver el ID que hay.`type:"credit"` y `song.credits`、`type:"contributor"` y `contributors` Para ver el mismo tipo de referencia, diferenciamos el mismo tipo de referencia. No hay acceso a la URI del activo.

<a id="独立coreの曲名変更確認例は未実行"></a>
### Cambiar el nombre de la canción de Independent Core (no se realiza el caso de confirmación)

En el TypeScript. `await replaceCoreTitle(source, expected, "新しい曲名", limit)`En Python. `replace_core_title(source, expected, "新しい曲名", limit)` Yo lo utilizo.`expected` Es el original exacto SHA-256 y el director de trabajo obtenido antes de la edición. Por ejemplo `/song/title` Mientras se cambia. `extensions` Mantenga los huecos, las cifras y el orden de la clave. Si la canción es la misma que el original, la línea de baitos será la misma que el original.

`previewCoreTitleEdit` / `preview_core_title_edit` Se puede ver el SHA-256 bits, el nombre original y el nuevo, y los puntos de cambio antes de la edición. En el caso de que se trate de un identificador original. `replaceCoreTitle` / `replace_core_title` Lo entrego a ellos. Por ejemplo, si el original se ha actualizado en otra edición, el identificador no coincide.`SDK.STALE_ARTIFACT` será . Si el mismo nombre de la canción es vacío, se cree que ambos identificadores coinciden.

En el OSTFP `previewOstfpScoreTitleEdit` / `preview_ostfp_score_title_edit` Yo lo utilizo. En el caso de los documentos de producción, se incluyen los manifestos y los documentos de producción. `/score/sha256` Y lo que hace el Manifiesto. `/documents/{index}/sha256` Se cree que la situación se ha convertido en una situación de riesgo (no se ha hecho).

En el OSTFP mínimo, el identificador del paquete de la previsión `replaceMinimalOstfpScoreTitle` / `replace_minimal_ostfp_score_title` Lo entrego a ellos. La salida es `mimetype`、`manifest.json`El formato de almacenamiento original es ZIP32. Actualizar el nombre de la canción de los resultados y los resultados de los Manifest SHA-256 y mantener el nombre de la muestra de los Manifest independientes.

Si tiene un activo local. `replaceOstfpScoreTitle` / `replace_ostfp_score_title` Yo lo utilizo. Por ejemplo, si el Score está conectado a un archivo local del material de lyrics a través de Manifest, la salida de la edición mantendrá la misma conexión de pasajeros de barras de bajas (el ejemplo de confirmación no se ejecuta).

Si el documento relacionado es Production 0.7, también puede utilizar la misma API sin Audio Model y la extensión de host. El nuevo SHA-256 de Score para la producción `/score/sha256` Reflejado en la modificación de la producción después de SHA-256 Manifest `/documents/0/sha256` Reflexionamos en ella.

El caso de la dependencia de Visit (no se ha realizado).`current` Cuando el Clipe Choice se basa en un ID de activo que no existe, se refiere a JSON Pointer. `clipChoiceDependencyDiagnostics` Volver y hacer un seguimiento fijo con el candidato clip `unsupportedTrackIds` Dejaré en el. Los Clip Choice y los Clip Track no están relacionados.

El mapa de la Comp (no se realiza). Si el grupo es [0,200] y el candidato a T es [20,100), se espera que los Clip C, sin sonido [0,20], T/C [20,100 y sin sonido [100,200] pasen el examen de zona. Si el final de T/C es 101, se supera el rango de candidatos y se elimina el sonido de la final, ya que el final del grupo no está cubierto, ambos esperan un error de visualización.

La confirmación de los enlaces de notas y sin sonido (no se ejecuta). Es posible conectar la nota S de salida a la nota A y B. Si se ha registrado dos veces el mismo grupo de S-A o si se ha referido a la salida de otro Comp, se espera un error. Si el ruido es [100,200], la puerta de salida [80,100) sólo se acerca a la frontera, pero [80,101) espera un error para cruzar el ruido con el ruido.

<a id="generation-exchange-11-の固定例"></a>
### Exemplos fiables de Generation Exchange 1.1

Física 5.4.0 `examples/13-generation-exchange.json` y `setup.requestProject` y `setup.resultProject` Se entrega a la API de pruebas de resultados, junto con los límites de lectura y de trabajo de los OSTFP anteriores correspondientes. La demanda es la misma. `setup` y `requestBytes.path`、`sha256`、`byteLength` Se le pide a los miembros. Obtener empleo de la manera permitida por el lado de la llamada. Cuando se crea el ZIP de nuevo, los documentos internos pueden perder el identificador de archivo original.

En el caso de la subida, se establece un `11-generation-submit.json` y `10-generative-portable-project.ostfp` En el trabajo anterior, piden a los miembros. `resources/request.json` que se designan. Cada mensaje y solicitud de descuento subirá un límite máximo.

El caso estándar 13. `candidate` El mensaje y `setup.jobId`El 11 de septiembre, el submundo, la `12-generation-candidate.ostfp` Entrega la solicitud a la API. Los dos contextos de los valores de retorno se pueden utilizar cada uno como bajas de almacenamiento.

En el caso fijo 12 de la licencia de candidatos, se puede ver las referencias de los respectivos puntuaciones y los activos conocidos desde los valores de retroceso de los contextos estándar y de salida. Los límites de OSTFP que se entregan se aplican a los archivos externos y internos.

En el caso de los 13 candidatos, la opción es elegir. `out-expression` y `out-dsp` En el caso de que aparezca, se resolverá el punter de la ruta de documentos. La lista de IDs obligatorios es vacía, lo que indica que el candidato se refiere a cada IDs obligatorios.

En caso de que el resultado del caso fijo 12 coincida con la notificación de candidato ZIP y el ejemplo 13, los resultados de la comparación del contexto activo `match` Serán los. La comparación se refiere a los documentos musicales principales y la vinculación directa de activos lógicos.

Trasladando los ejemplos fiables 10 y 11 a la API de Submit, se pueden obtener resultados de OSTFP en el contexto estándar y el estado musical con los padres.

Expresiones de ejemplo fijo 13 y de salida DSP portátil, ya que el conjunto de puntos de ruta de la gama selectiva, objeto y cubierta coincide,`coverageStatus` Pero `corroborated` Serán los.

El resultado de la salida es de 12 puntos. `tracks` O el `timeline.sections` Elegir el ID,`domain: "core"` y `type: "track"` O el `"section"` En el caso de que se trate de un candidato, se puede seleccionar la opción de estabilidad.

Si la longitud de la fuente es de 300 tick, el anterior Visit es de 40 tick y el siguiente Visit es de 20 tick, el último se encuentra en la zona de rendimiento global. `[40, 60)`y Tenga la misma visita. `startTick: 39` Y entonces, cruzar los límites.

En el PCM WAV de 5 cuadros. `startFrame: 2, frameCount: 3` Elegir hasta el final del activo. Si el número de cuadros es de 4 se va fuera de la línea. El activo se resuelve en el contexto de la producción.

Si la longitud del puntuación estándar es de 100 tick, el contenido continúa. `source-ticks` y `startTick: 100, durationTicks: 0` Si lo decimos, podemos encontrar el punto final.`readContext` Y `protected` No se extiende el objeto de la escritura.

En el caso de Core Note. `ownerId` Identificar el Clip que incluye Notas, especificar el ID de Track que incluye Clip en la referencia Core Clip. El activo de producción. `domain: "production", type: "asset"` Identificar la identidad de activos en el contexto de salida.

`domain: "audio", type: "operation", id: "op", ownerId: "plan-b"` Se encuentra en el Plan-B del Production Audio Model. Si el plan-a tiene la misma operación, el plan-b puede resolverlo.

5 Frame en PCM WAV, el número completo de la escritura continúa `startFrame: 5, frameCount: 0` Es el final del activo. El ID de activo especifica el audioSource de Production en el contexto estándar.

En el caso de los 13 candidatos, se presentan dos `resourceIds` El mismo. `snapshot-output` Indicar el . Los resultados de la combinación de ambos puntos de referencia se vuelven cada uno y se pueden comparar con los bits del contexto de salida del identificador de un activo vinculado.

En la restricción `continuity.stateResourceIds` Si lo decimos, el resultado será `source` y `request` Serán los. La elección del motor. `configurationResourceIds` Para que se le acompañen los compañeros. `companion` que vuelve.

Al seleccionar el Render de audio, se pueden obtener resultados de la edición correspondiente y de la entrada de la fuente a los activos de producción. Si el activo está declarado y no tiene un vínculo `unbound` que vuelve.

Si el mismo ID de operación se encuentra en varios planes de edición, la opción `ownerId` Decidir el objeto. La referencia de la fuente. `waveform.sourceId` Se presenta como consecuencia de la dependencia.

El evento Notation `musicalObjectId` El modelo de objetos, así que `members` Se trata de la solución de Core Track. `scoreDependencies` Puedes comprobarlo.

La notación de Mark. `anchor.eventId` y `harmony.coreRefs` Se conectan a Notation Event y Core Chord en el mismo contexto de salida.

Objetos de audio `musicalObjectId` El modelo de objetos y el `members` Cada core track puede ser comparado a partir de la dependencia de audio y el resultado de la dependencia de puntuación.

Entrada de Render. `assetSha256` Tiene que coincidir tanto con el activo de fuente como con el activo vinculado. Si el candidato indica un viejo puntuación `scoreSha256` El resultado de la conexión. `digest-mismatch` Serán los.

El modelo `members` Si se refiere a un Objeto de Audio y el Objeto de Audio se refiere a otro Objeto de Modelo, se muestra una referencia posterior en los resultados de la dependencia de ambos lados.

Si un candidato de caso fijo 13 se encuentre y su valor de retorno se transmite al candidato Validator, se puede obtener un diagnóstico en el rango de respuesta. Diagnóstico Dependencia. `evidenceIndex` Consulte el resultado de la dependencia de la salida.

La primera Submission del caso fijo 13 se refiere a la submisión del caso fijo 11 y el Job Snapshot devuelto se transmite al siguiente caso de estado de trabajo. En el mensaje antiguo se mantiene el estado actual.

Si el candidato del caso fijo 13 tiene un orden público después de la primera recepción, en relación con el estado inicial `awaiting-job-state` que vuelve. Una vez recibido la lista de candidatos, se puede reencontrar.

El caso estándar 13. `statusRequest` y se responde. `jobState` Se entrega con el estado que se mantiene en la primera recepción. Las respuestas más antiguas que las de Carlos se rechazan.

En el caso de la cancelación previa de la ficha 13 se `requested` Y Job State informará más adelante. `cancelled` Tratar cada uno de ellos. La cancelación lenta de un trabajo exitoso mantiene el final de éxito.

Si se transmite la orden 0, 1 y 3 del caso fijo 13 a una API de historias conservadas en cualquier orden, sólo se clasificará la orden existente. En el caso de que se presenten los resultados, se puede comprobar el orden público y la integración de la lista.

Comparar las preguntas y las respuestas de los ejemplos fiables 13 y comparar los submites y ofertas de los ejemplos fiables 11. La disponibilidad de Capability que no está incluida en la respuesta filtrada no se confirma.

El diagnóstico independiente del caso fijo 13 puede ser mantenido junto con el historial, en función de la solicitud de diagrama. Si no hay un ID de trabajo en la diagnosis, el ID de trabajo no será indicado.

Si el formato de voz de la solicitud es de 48 kHz y la oferta de opción sólo proporciona 44.1 kHz, se `audioFormat` Se produce una discrepancia. Aunque el formato requerido sea presentado por otra oferta, no se incluirá en los resultados de la oferta selectiva.

Capacidad `engine.configurationResourceIds` El ID que incluye la publicidad. `resources` Y la declaración de los activos de música generativa de Submit y la vinculación de OSTFP serán necesarios para ambos.

Con un ritmo determinado de 480 PPQ y 120 BPM, el objeto de conversión de 1920 tick será de dos segundos. En un segundo, el límite superior no es adecuado, y en dos segundos, el límite superior se encuentra dentro de la gama. Si el ritmo cambia en el camino, la actualización de la entrega de la confirmación no será confirmada.

Si el primer 480 tick es de 120 BPM y el siguiente 480 tick es de 60 BPM, el total será de 1.5 segundos. Si se especifica entre 240 tick y 720 tick, será de 0,75 segundos.

El límite de tiempo de la oferta puede proyectar y verificar el rango especificado de Limited Visit en las zonas de fuente. En el ámbito de PCM, se utilizan las tasas de muestra verificadas por los activos vinculados. Por ejemplo, en 48.000 Hz, el rango de 48.000 cadros es de un segundo.

Si el mismo cliente reenvia el mismo Submit con otro ID de mensaje o locatario distinto, si el identificador de byte coincide, la cuenta de trabajo devolverá el ID de trabajo existente.

Cuando se recupera el registro, se especifica el mismo espacio de nombre del servicio. Desactivado para volver a trabajar. `IDEMPOTENCY_EXPIRED` De vuelta y en el registro de la pérdida. `SERVICE_STATE_LOST` que vuelve.

Si se salva el final de la ficha fija 13 incluye la notificación de candidato y el ZIP de resultado original. Si la lista de los candidatos no está disponible, se comete un error antes de escribir el punto de verificación.

Cuando el proveedor actualiza los puntos de verificación conjuntos, se entrega la versión de almacenamiento actual. Los trabajos que se desactivan después del final pueden ser eliminados de la conservación de los objetos, pero la información de desactivación de los registros de igualdad se mantiene.

El proveedor puede enviar una Submission incluida en la respuesta confirmada. Si el resultado del almacenamiento es desconocido, no se notificará la recepción y se lea de nuevo el estado de almacenamiento del registro para conectarse al reenvio o a la lista de estado.

Para la notificación de los candidatos a empleo en curso, se establece el siguiente número de orden. Se puede obtener una notificación de candidatura y un estado de trabajo de los valores de retorno de la reserva confirmada, y el tiempo de retorno se ajusta a los candidatos retenidos.

Los clientes certificados por el anfitrión se entregarán al proveedor de API de trabajo. La primera recepción de cancelación se devuelve en el estado de ejecución con bandera o en espera y no puede avanzar el número de orden en la reenviada.

El trabajador entrega un estado de trabajo completo con la actual versión de almacenamiento y un número de orden adicional. Para añadir la lista de candidatos y actualizar la bandera de solicitud de cancelación, cada uno utiliza una API dedicada.

Si se entrega el caso fijo 12 a la prueba pre-transferente, se puede obtener una declaración de documentos y un ZIP original, incluyendo la generación 1.1.0. En la versión anterior se puede obtener una lista de declaraciones con la misma API.`inventoryStatus` Pero `declared-only` La vinculación de los documentos y activos no se ha verificado.

El control de transición de un solo core mantendrá las versiones antiguas de JSON y los campos desconocidos en el original. Cuando se ve la pista melodía que no existió en la actual Core Song, la referencia de la canción vuelve a diagnosticar.

<a id="インストール済みcliのスモーク検証"></a>
### Verificación de los CLI instalados.

En un entorno preparado para la dependencia de TypeScript SDK, ejecutar npm run build de sdk/typescript y npm pack --ignore-scripts. Indicar el paso absoluto de los tgz generados y introducir npm install --offline --ignore-scripts --no-audit --no-fund en el directorio temporal vacío.

Si Python también se verifica, generar una rueda de sdk/python en un entorno de construcción de Python 3.11 o superior y introducir la rueda con python -m pip install --no-index --no-deps en un entorno virtual vacío. Los setuptools de construcción 77.0.3 están fijados en los metadatos del paquete.

En el relato de repositorio, ejecutar node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON]. El primer argumento es el node_modules/ostf-sdk-development que se instala temporalmente, y el segundo argumento es el archivo de ejecución de Python en un entorno virtual. El test es el objeto de bin de npm y, cuando se especifica, llama console_scripts de Python instalados y los resultados. No se envían a los registros de distribución.

En la verificación de los moldeos de CLI instalados, el ZIP trasladado se ejecuta después de la extracción original y se verifica la coherencia completa del bit con el OSTFP original y la no-escritura de la salida.

Con la verificación de la CLI instalada, no existe ID de historial de Render, no hay registro de transición, y diferencia entre las entradas de versiones diferentes. En el caso de la historia irregular, los pases de miembro de Production, JSON Pointer y la retención de los bajos de entrada.

<a id="共通のツール提案要求を組み立てる"></a>
### Realizar una propuesta de herramientas común.

Descubriendo el relato. `parseDraftToolDescription` Se lea y se prepara para las operaciones e funciones disponibles que el anfitrión realiza. Por ejemplo, cuando ambos lados de los huéspedes y las herramientas responden a la operación de prueba de una serie de clips, se puede generar la siguiente solicitud:

```ts
const operation = "example.org/quantize-clip-v1";
const target = "clip-selection";
const host = {
  revisions: [1],
  operations: [{ operation, target, requiredHostFeatures: ["edit-transaction"] }],
};
const input = new TextEncoder().encode('{"clipId":"clip1","startTick":121}');
const request = encodeDraftToolProposalRequest(
  host, toolCapabilities, target, new Set(["edit-transaction"]), operation, input,
);
```

`toolCapabilities` El valor que se ha analizado es la capacidad que se ha obtenido desde la conexión. En el test de VST3,`request` Ofrece un trabajo común con IID. `readToolProposal` que lo entregan. Las propuestas de la herramienta se revisarán según las reglas de la operación y se entregarán a la transacción del anfitrión sólo si las opciones o modificaciones están de acuerdo con la actualidad. En Python, la misma entrada. `encode_draft_tool_proposal_request` Se puede tratar.[API de la propuesta común.](API_REFERENCE.md#共通のツール提案要求)

<a id="ノート分割提案からostfpの保存候補を作る"></a>
### Crear un candidato de conservación de OSTFP a partir de la propuesta de división de notas

[Ejemplo común](../../../../sdk/fixtures/tool-note-split-cases.json)Prepara el mismo formato de sugerencias y el identificador de ZIP anterior obtenido en la elección, el ID de seguimiento/clip, el ID de nota selectiva y el nuevo ID reservado por el anfitrión. `writeOstfpNoteSplits`En Python `write_ostfp_note_splits`y lo entrego. La pronunciación inicial de la nota dividida mantiene el ID original y la velocidad de lanzamiento expresa, la probabilidad de 0 o 1, y la desviación de velocidad, cada pronunciación se trasladará. Por ejemplo, cuando se crea una pronunciación de velocity 80 desde la nota de desviación + 50, el candidato de almacenamiento no regresa porque el punto final es 130. Si hay Production 0.7.0 dedicado a la ruta, también se actualizará la referencia a la puntuación. Con la configuración que pone un send para el autobús en la salida directa de la pista al maestro, la salida del autobús también se conecta al maestro. Si la salida o el sando están en circulación, o si no hay referencia, no se puede crear un candidato de almacenamiento. Canal de envío.[Automatización de ejemplo.](../../../../sdk/fixtures/tool-mixer-automation.json)También se puede conservar. Si se evalúa el candidato que ha reabastecido con el mismo Tick de puntuación, en este ejemplo, el Tick 480 tiene un gen de -6 dB y un sando está desactivado. Si usted tiene un activo de audio o material anexo a la producción,[Exemplos de la vinculación del activo](../examples/sdk/ostfp-production-attachment.md)Como almacenar el activo dentro de ZIP y vincular expresamente el ID de la producción al ID de la actividad de Manifest. El valor de devolución es el candidato conservado. Revisa la modificación del proyecto actual y empleo en la unidad de Undo del anfitrión.

<a id="ostfpのscoreに含まれる歌詞歌唱参照を検査する"></a>
### Examinar las referencias de la canción que se incluyen en el Score de OSTFP

Después de examinar el candidato OSTFP, el bit original de los resultados obtenidos se indicará a la cima y se entregará al examen de referencia Core. Por ejemplo, el TypeScript. `source` Entrar en el trabajo,`packageLimits` El límite de la OSTFP de los huéspedes.`maxScoreBytes` Es el límite del test core.

```ts
const project = await inspectNativeOstfpCandidate(source, packageLimits);
const vocal = validateCoreVocalReferences(project.score.original.copyBytes(), maxScoreBytes);
console.log(vocal.documentIds, vocal.voiceIds);
```

En Python. `inspect_native_ostfp_candidate` que devuelve. `project.score.original.copy_bytes()` El `validate_core_vocal_references` Lo entrego a ellos. 5.4.0 Si se trata de OSTFP, cada lengua `inspectOstfp` O el `inspect_ostfp` Yo lo utilizo. La integridad de los activos se confirma por un vínculo claro. [Los límites de referencia y los límites normales del activo.](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#歌詞歌唱参照とostfp素材の境界60草案)

<a id="未解決のvoice参照を移行前に確認する"></a>
### Verificar las referencias vocales no resueltas antes de la transición

5.4.0 antes de que el proyecto se transfiere,`plan-migration` Verificar la posibilidad de conversión. Por ejemplo, si hay un VocalPerformance que indica el voces que no está presente en la siguiente entrada, el conversor se diagnostica con el código de fin 1 `vocal-references-unverified` Devolveremos el. Diagnóstico `path` Los pasaportes de escores en OSTFP.`pointer` Es el objeto de la modificación dentro de este score.

```text
ostf-convert plan-migration input.ostfp
ostf-convert extract-migration-review input.ostfp score.ostf score-review.ostf
```

La segunda línea `score.ostf` Se sustituye por el paso de la diagnosis. El resultado es el trabajo original de los miembros objeto. El nombre de salida indica un nuevo paso.`sourceIdentity` El antiguo OSTF.`identity` Identificar el resultado obtenido.

Si aplique la modificación, la funcionalidad de edición y almacenamiento del anfitrión para editar la voz intencionada y la referencia corresponde. Conservar y integrar las declaraciones de puntuación, referencias y dijetas de la nueva OSTFP,`plan-migration` Reexecutarlo de nuevo. El Plan `eligible` Pero `true` En el caso de la entrada. `migrate-draft` Puedes ejecutarlo. [Proyecto de contrato de transición](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#変換手順と失敗)
