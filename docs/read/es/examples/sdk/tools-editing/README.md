<a id="compare-ostf-tools-edits-in-two-hosts"></a>
# Comparación de las ediciones de OSTF Tools en dos hosts

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/tools-editing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/tools-editing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/tools-editing/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/tools-editing/README.md)



<a id="try-one-plug-in-parameter-edit"></a>
## Probar una edición de parámetro

El host experimental de Node.js enumera los parámetros autorizados de una instancia ya cargada. La proporción de señal procesada de la reverberación vocal simulada pasa del 35 % al 25 % al confirmar y vuelve al 35 % con Undo.

```mermaid
flowchart LR
    Read["Read 35%"] --> Check["Propose and check 25%"]
    Check --> Apply["Confirm → set and read back 25%"]
    Apply --> Undo["Undo → read back 35%"]
```

El ejemplo usa el sobre de solicitud del SDK con revisión 1, operación `set-plugin-parameter` y destino `plugin-parameter`. Recibe `projectId`, `instanceId`, `parameterId`, `baseRevision`, `catalogRevision`, `before`, `after` y `unit`. Al confirmar, el host vuelve a verificar el alcance, los permisos, las revisiones, el intervalo y el valor actual. Solo el host confirma. Repetir una solicitud ya aplicada se rechaza como obsoleta.

El backend simulado conserva un valor continuo en memoria, lo lee de forma síncrona y permite un Undo. Los ejemplos siguientes prueban los complementos nativos y el estado guardado.

```sh
npm --prefix sdk/typescript run build
node --test examples/sdk/tools-editing/plugin-parameter.test.mjs
python examples/sdk/tools-editing/test_plugin_parameter.py
```

[Host de referencia](../../../../../../examples/sdk/tools-editing/plugin-parameter-host.mjs) · [Pruebas ejecutables](../../../../../../examples/sdk/tools-editing/plugin-parameter.test.mjs)

Ambos hosts de referencia reproducen las mismas 19 etapas. Las solicitudes coinciden byte por byte y ambos hosts informan del 25,5 % tras Apply y del 35 % tras Undo. [Casos compartidos](../../../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

<a id="apply-the-same-request-to-a-live-vst3"></a>
## Aplicar la misma solicitud a un VST3 activo

Compila el módulo VST3 de prueba para Windows y su cargador, y ejecuta el puente. Ambos SDK codifican la propuesta en los mismos bytes. El host Python verifica el permiso y la revisión antes de pedir al cargador que escriba si coincide el valor actual. El cargador mantiene activa la misma instancia y comprueba cuatro muestras de audio por cambio.

```mermaid
flowchart LR
  Request["Identical JavaScript and Python requests"] --> Host["Python host · grant and revision"]
  Host --> VST["VST3 loader · set and read back"]
  VST --> Audio["Audio · 35% → 25.5% → 35%"]
```

La prueba rechaza una autorización revocada y una edición destinada a otra instancia. Si otra edición establece el 50 %, el Undo obsoleto deja el audio al 50 %. El módulo de Windows prueba cambios inmediatos de ganancia al inicio del bloque. Los archivos de proyecto y la automatización de la línea de tiempo se prueban por separado.

```powershell
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3
```

[Compilar el módulo de prueba para Windows](../../../sdk/cpp/README.md#windows-native-module-smoke-test)

<a id="compare-the-live-vst3-and-clap-gain-controls"></a>
## Comparar el control de ganancia en VST3 y CLAP activos

Utilice un catálogo nuevo tipo para comprobar un cambio de ganancia propuesto. El SDK verifica el objetivo, revisiones, lee y escribe subvenciones, valor actual y dominio. El anfitrión posee confirmación y envío nativo. Las firmas existentes de SDK no cambian.

Para Apply y Deshacer el adaptador de referencia sincronizado debe devolver el valor observado exacto con `applied`. Un valor perdido, mal tipo o diferente produce `reopen-required`. El escrito puede haber ocurrido ya. Reabrir e inspeccionar el dispositivo antes de reintentar. El anfitrión de referencia no emite un recibo de éxito ni adelanta la revisión en este caso. La sesión de Python también cierra Project Sync y revoca las manijas del cliente.

- japonés — Cuando se aplica y deshacer, coincida con el tipo y el contenido del valor devuelto.Si el resultado es desconocido, por favor vuelva a abrir la sesión, compruebe el valor actual e inténtelo de nuevo.
- Español — Al aplicar o deshacer se comprueban el tipo y el valor devuelto. Si hay dudas, volver a abrir la sesión y consultar el valor antes de reintentar.
- 简体中文 — Compruebe el tipo de retorno y el contenido en la aplicación y Deshacer. Si los valores actuales son inciertos, reabridos y leídos antes de reintentar.

Después de la construcción TipoScript, ejecutar `python tools/check_selected_velocity.py --operation immediate`. Los paquetes instalados verifican tres tipos de parámetro, las 16 combinaciones de donaciones y cinco decisiones por combinación. Las pruebas de referencia también inyectan devolución inválida durante Apply y Undo.

Compila el módulo CLAP de ganancia independiente de Portable DSP y el host de pruebas. Asigna las rutas del ejecutable y del módulo a `$ClapHost` y `$ClapGain`. Ejecuta el mismo puente con ambos formatos.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain
```

El mismo ID lógico de ganancia se asigna al ID nativo de cada módulo. Los dos hosts usan 37,5 %, 25 % y 37,5 % al leer, aplicar y deshacer, y devuelven recibos iguales. CLAP convierte el porcentaje a ganancia lineal y envía un evento de parámetro al inicio de un bloque estéreo. Su prueba exige una lectura posterior exacta y rechaza el 25,5 % porque Float32 no lo devuelve con precisión. La prueba de VST3 por separado también cubre el 25,5 %.

Las dos sesiones comprueban que Undo conserve un cambio manual posterior al 50 %. Esta comparación cubre escrituras inmediatas en los módulos de prueba. Consulta la [edición guardada de un parámetro tipado](#saved-typed-parameter) para el guardado OSTFP y la reproducción de Project Sync.

Las pruebas de referencia de VST3 y CLAP en Windows y de AUv3 en macOS ejecutan la misma secuencia del cliente. El cliente selecciona un dispositivo, previsualiza el cambio al 25 %, lo confirma, recupera el mismo recibo al reintentar y restaura el valor original con Undo. El otro dispositivo conserva sus ajustes y su audio. Ejecuta el comando anterior en Windows o la tarea AUv3 del flujo de distribución del SDK.

Para probar ambos formatos en una sesión de referencia, ejecute `check_mixed_native_parameter.py --au AU_PROBE --clap CLAP_PROBE CLAP_MODULE` en macOS con los módulos de prueba compilados por `tools-au-clap-reference` en el flujo de distribución del SDK. En Windows, sustituya `--au AU_PROBE` por `--vst3 VST3_PROBE VST3_MODULE`. El cliente edita y deshace en cada dispositivo por turno, compara todas las muestras renderizadas con la salida esperada de cada dispositivo y verifica que el estado nativo del otro siga intacto. Añada `--pipe` para ejecutar el cliente en otro proceso Python por una conexión JSON local. El host comprueba el PCM nativo antes de ejecutar cada Apply y deshacer aprobados y al terminar el cliente.

Para comprobar guardado, reapertura y deshacer de OSTFP con el par de dispositivos de macOS, pase `--au-clap-fixture --host-adapter python3 examples/sdk/tools-editing/au_clap_checkpoint_adapter.py AU_PROBE CLAP_PROBE CLAP_MODULE` a `check_parameter_checkpoint.py`. Para registrar un punto de control guardado con las asignaciones de ambos dispositivos, use el comando completo de la tarea del flujo de trabajo.

Si se reenvía la propuesta original con un ID nuevo tras aplicarla, se obtiene `stale` y no se crea un comprobante. Si se usa el ID original con otra propuesta válida, se obtiene `request-id-conflict` y se conserva el comprobante original. La prueba comprueba también la revisión, el audio y Undo.

La misma prueba se ejecuta desde un proceso Python separado por un canal JSON local. Pasa las mismas cuatro rutas a `check_parameter_pipe.py` para comprobar que solo las operaciones de aplicación y Undo que prosperan solicitan aprobación y escriben en cada dispositivo.

En la prueba nativa, el valor del dispositivo seleccionado cambia a 12.5% mientras la propuesta del cliente para fijarlo en 25% espera aprobación. Aunque el host apruebe, la aplicación devuelve `stale`. Se comprueba el valor nuevo, el otro dispositivo intacto, la revisión sin cambios y la ausencia de comprobante y de entrada de Undo. La sonda AUv3 compara también las muestras de ambos dispositivos.

Si se pierde la respuesta de Undo, consulta su recibo o reenvía el mismo ID de solicitud y la misma revisión del proyecto que usaste en el Undo original. El host devuelve el resultado guardado sin repetir la aprobación o la escritura ni avanzar la revisión.

Para probar otro host, abre un proyecto de prueba desechable con exactamente dos instancias visibles. Cada una debe exponer una ganancia porcentual que se pueda leer y escribir, admita el 25 % y empiece en otro valor. El comprobador usa una ganancia marcada como `gain.linearMultiplier` o seleccionada mediante `--gain-id INSTANCE PARAMETER`. Coloca el ejecutable del host y todos sus argumentos después de `--host-adapter`. El host gestiona la confirmación. El comprobador verifica los resultados visibles para el cliente y la restauración de los valores del catálogo. Usa las mediciones del host para verificar el audio y la persistencia.

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
```

Para probar el comprobador sin un DAW, compila el SDK de TypeScript y ejecuta el host de prueba de ganancia en JavaScript. El host compara ambas salidas Float32 y comprueba que cada dispositivo recibe un Apply y un Undo.

```console
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs
```

Antes de consultar las instancias, el comprobador negocia la revisión 1 de la propuesta y la operación `set-typed-plugin-parameter` sobre `plugin-parameter` mediante `proposalCapabilities` del host. La aplicación y la reversión requieren confirmación del host. El host puede declarar otras operaciones o revisiones junto a este contrato.

El comprobador valida cada catálogo recibido, incluida la omisión de valores que el cliente no puede leer. Ambas instancias deben informar de la misma revisión del proyecto después de aplicar, reintentar una solicitud y deshacer. Usa `--include-unreadable-parameter` en el host JavaScript de referencia para probar un catálogo con un descriptor adicional sin valor legible.

Para probar permisos distintos en una conexión, indica una instancia visible con `--read-only-instance INSTANCE`. Ambas ganancias se pueden leer. El comprobador verifica que la vista previa y la aplicación sobre la ganancia de solo lectura se rechacen sin recibo ni cambio de revisión. Después aplica y deshace un cambio en la ganancia editable y comprueba que la otra conserve su valor.

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --read-only-instance backing --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --read-only-backing
```

La prueba del árbol de parámetros AUv3 en macOS ejecuta el mismo comprobador de permisos mixtos con dos instancias nativas. Marca `copy` como de solo lectura, aplica y deshace `mix` y comprueba el PCM de ambas instancias al confirmar y tras deshacer.

Antes de probar una edición, el verificador valida las capacidades de propuesta anunciadas por el anfitrión. Cada respuesta debe ser un objeto JSON UTF-8 completo dentro del límite de trama. Se rechazan las claves duplicadas y las constantes numéricas ajenas a JSON.

Para comprobar el guardado y la reapertura, ejecuta el ejemplo siguiente. Usa un archivo JSON temporal propio y verifica las ganancias, las revisiones y el audio de ambos dispositivos en nuevos procesos del host. Tras reabrir, se rechazan las propuestas antiguas y los recibos permanecen en su conexión original.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py
```

Pasa `--host-adapter HOST_EXECUTABLE HOST_ARGUMENTS` para probar el reinicio con otro host. El comprobador suministra `--checkpoint` y `--reopen`, obtiene los identificadores del proyecto y de ganancia del catálogo y compara las muestras PCM medidas por el adaptador. `--alternate-identity` permite probar con otros identificadores y otra revisión inicial en el host de JavaScript.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --alternate-identity
```

En macOS, el adaptador AUv3 usa una sonda Audio Unit nativa y guarda el estado del plug-in en OSTFP mediante SQLite. Compila la sonda siguiendo la tarea AUv3 del flujo de distribución del SDK y ejecuta el comando siguiente. Cada reapertura inicia una sesión nueva de Project Sync y restaura las ganancias y el audio guardados.

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_parameter_checkpoint.py --au-fixture --host-adapter python3 examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py AU_PARAMETER_TREE_PROBE
```

<a id="verify-vst3-clap-checkpoints"></a>

En Windows, compila el cargador VST3 y la sonda CLAP siguiendo las instrucciones anteriores. Pasa las rutas de las dos sondas y de los dos módulos de ganancia. El comprobador compara cuatro muestras renderizadas por canal al guardar, reabrir y deshacer.

Para ejecutar esta prueba con los SDK instalados, asigna a OSTF_TEST_INSTALLED_PYTHON el directorio aislado del wheel y a OSTF_TEST_INSTALLED_NPM el directorio aislado del paquete npm. El adaptador nativo usa el wheel y el host de referencia y el lector de estado de JavaScript usan npm.

```powershell
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --host-adapter python examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py VST3_PROBE VST3_MODULE CLAP_PROBE CLAP_MODULE
```

Añade `--direct-ostfp` justo después de `vst3_clap_checkpoint_adapter.py` en el comando nativo de VST3 y CLAP para guardar el punto de control como un archivo OSTFP. La prueba conserva la revisión de almacenamiento y los recibos en un registro SQLite adyacente. Al reabrir, lee el archivo y exige que coincida byte a byte con el registro antes de restaurar los plug-ins. Usa ambos archivos juntos. La prueba admite un solo escritor. La reapertura normal rechaza pares incoherentes. Para completar una edición o un Undo interrumpidos, reabre con `--direct-ostfp --reopen --recover-publication`. La prueba sustituye el archivo anterior únicamente si coincide con el predecesor registrado y el diario contiene el recibo del punto de control actual.

En macOS, añade la misma opción `--direct-ostfp` después de `au_parameter_checkpoint_adapter.py`. Ejecuta `python3 examples/sdk/tools-editing/test_direct_checkpoint_publication.py --native-au AU_PARAMETER_TREE_PROBE` para reproducir la interrupción de Undo en AUv3.

La misma recuperación explícita permite terminar un primer guardado interrumpido cuando la identidad del archivo provisional con sufijo `.initial` coincide con el recibo del primer guardado confirmado. Conserva el archivo provisional junto al diario SQLite. Cuando la primera publicación consume el archivo provisional, esta recuperación ya no puede recrear un OSTFP eliminado después.

La prueba nativa de Undo en Windows confirma la operación en el diario e interrumpe el reemplazo del archivo. Comprueba que la solicitud original y su reintento requieren reabrir, y compara byte a byte el OSTFP recuperado con el archivo anterior al cambio de ganancia de la pista de acompañamiento. Al reiniciarse, el host restaura ambos flujos PCM, rechaza la edición de la sesión anterior y empieza con nuevos recibos e historial de Undo.

Añade `--evidence FILE --host-build LABEL` antes de `--host-adapter` para registrar las solicitudes, las respuestas, el PCM medido y las identidades SHA-256 en un archivo JSON nuevo. Usa `--identify LABEL FILE` para identificar cada script del adaptador o binario del plug-in. Si las comprobaciones fallan, no se crea el informe. Las pruebas nativas distinguen el archivo SQLite del OSTFP que contiene.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --evidence checkpoint-trace.json --host-build javaScript-fixture
```

Usa `--verify-evidence FILE` para volver a comprobar el informe sin iniciar el host. El comprobador contrasta las solicitudes, las respuestas, el PCM y las identidades de OSTFP registradas con el comportamiento esperado. Para verificar un archivo recibido junto al informe, usa `--identify LABEL FILE` con la etiqueta original.

Para las pruebas registradas con `--source-commit`, utilice los bytes exactos del verificador de ese commit. El ZIP fuente publicado proporciona esos bytes aunque Windows haya convertido el script a CRLF.

Si el host externo usa sus propios ID de instancia, pasa `--instance-ids LEAD_ID BACKING_ID` antes de `--host-adapter`. Usa dos ID distintos del catálogo del host que sean estables entre reinicios. Conserva las claves PCM `lead` y `backing`, que identifican las señales de prueba. El informe guarda la correspondencia de ID para verificarla sin conexión. Los informes anteriores usan `lead` y `backing`.

Si el host omite la etiqueta `gain.linearMultiplier` en la ganancia de prueba, pasa `--gain-id INSTANCE PARAMETER` antes de `--host-adapter` para cada instancia afectada. Por ejemplo, `--gain-id lead level-a --gain-id backing level-b` selecciona dos ID publicados. Cada uno debe identificar una ganancia porcentual que se pueda leer y escribir. El informe guarda la correspondencia para usar los mismos ID al reabrir y al ejecutar `--verify-evidence` sin iniciar el host.

La evidencia nativa de guardado usa la revisión 6. Antes de enviar propuestas en cada proceso anfitrión, el verificador consulta `list-instances` y coteja los dispositivos con sus catálogos. La revisión 6 añade esta comprobación antes del primer Apply y en la prueba de fallo de guardado. Los informes de las revisiones 1–5 conservan su orden original. La prueba de JavaScript genera la revisión 2.

Antes del primer Apply en un nuevo proceso anfitrión, el verificador comprueba que ambos catálogos correspondan al mismo proyecto abierto y a las instancias esperadas, y que indiquen la revisión y las ganancias iniciales. Si hay una discrepancia, detiene la prueba antes de enviar la edición.

El verificador también comprueba ambos catálogos nada más reabrir un checkpoint guardado y al reabrir el resultado de deshacer. Comprueba la identidad de sesión, la revisión y las ganancias guardadas antes de enviar la siguiente consulta de comprobante o edición. La secuencia registrada de solicitudes se conserva.

El verificador aplica las mismas reglas de catálogo a las respuestas JSON del adaptador en ejecución y a las evidencias sin anfitrión. Antes de enviar la siguiente solicitud, rechaza miembros JSON duplicados, catálogos incompatibles y respuestas para otra instancia.

Use `--require-instance-scope` cuando la conexión de prueba solo tenga permiso para ver los dos dispositivos de prueba. Durante el descubrimiento y las sesiones de edición tras reiniciar, `list-instances` debe devolver exactamente esos dos ID. La opción también comprueba los listados guardados con `--verify-evidence` en trazas de revisión 2 o posterior.

La prueba abre dos veces el mismo OSTFP guardado. Una propuesta previsualizada en el primer proceso devuelve `wrong-target` en el segundo, aunque la revisión activa vuelva a empezar en 1 y el archivo sea idéntico. La revisión 4 registra ambas aperturas para cotejar sin conexión el rechazo, la ausencia de comprobante, el PCM y los identificadores OSTFP disponibles con el último punto de control confirmado.

Antes de la vista previa y del reintento desde una sesión nueva, el verificador comprueba que ambos catálogos correspondan a los dispositivos esperados en la revisión inicial y conserven los valores de ganancia guardados. Solo reintenta después de verificar que la segunda sesión tiene un ID de proyecto nuevo. Los informes anteriores conservan su orden de solicitudes registrado.

Para comprobar la persistencia OSTFP, añade `--require-saved-ostfp` a `--evidence` o `--verify-evidence`. Este modo exige observaciones del archivo en cada etapa. Para una etapa con almacenamiento persistente, el adaptador indica `medium: "sqlite"` si usa SQLite o `medium: "file"` si guarda el OSTFP directamente. Al finalizar el proceso, el comprobador registra la huella del archivo no vacío en la ruta indicada. Para un OSTFP directo, la coteja con la última observación del archivo. La etapa de guardado fallido debe dejar la ruta sin archivo. La primera aplicación debe cambiar el archivo y avanzar una vez la revisión de almacenamiento. El modo predeterminado también admite registros de audio y protocolo sin identificadores OSTFP.

Con `--require-saved-ostfp` y `--require-device-bindings`, el verificador abre cada checkpoint OSTFP directo con el lector de edición del SDK. Compara la huella declarada con los bytes que lee y localiza cada dispositivo en su canal de Production guardado. Verifica el formato, el ID de producto y el estado nativo vinculado. Esta prueba admite hasta 16 MiB de ZIP, 1,000 miembros y 64 MiB tras la expansión. La verificación sin anfitrión comprueba las identidades registradas y la secuencia de respuestas.

Para un adaptador nativo que almacena el checkpoint en SQLite, añade `--artifacts DIR` junto a `--require-saved-ostfp` y `--require-device-bindings` para conservar y verificar las exportaciones OSTFP. El adaptador recibe `--export-ostfp PATH` y escribe los bytes del último OSTFP guardado en ese archivo nuevo al terminar la etapa. Se esperan seis archivos con los nombres de sus etapas y se omite el guardado que falla intencionadamente. Usa el mismo `--artifacts DIR` con `--verify-evidence` para comprobar sin anfitrión los bytes, las vinculaciones de dispositivos y el protocolo registrado.

Añade `--require-device-isolation` para verificar el estado nativo guardado antes de la primera aplicación y justo después de la segunda. El adaptador recibe `--export-ostfp-observation PHASE PATH` para esos momentos, además de las exportaciones finales de cada etapa. El verificador compara los bytes de estado vinculados a ambos dispositivos y exige que cada edición cambie solo su destino. Usa la misma opción y `--artifacts DIR` al verificar sin anfitrión.

El flujo de distribución de Windows compila el módulo de referencia VST3 y el módulo de ganancia CLAP, comprueba de forma estricta el guardado y Undo, y publica `windows-tools-checkpoint`. Descarga ese artefacto para verificar el JSON. Si tienes los cuatro binarios originales, usa `--identify` con `vst3-probe`, `vst3-module`, `clap-probe` y `clap-module` para cotejar sus identidades.

El flujo de macOS publica `macos-tools-checkpoint`. Un trabajo independiente de Linux descarga ambos informes y los verifica sin abrir plug-ins. Con `--verify-evidence`, usa `--expect-fixture au` o `--expect-fixture vst3-clap` para exigir la prueba nativa esperada.

El flujo mixto AUv3 y CLAP en macOS también solicita las dos exportaciones OSTFP intermedias. El artefacto `macos-au-clap-checkpoint` reúne las ocho exportaciones en `exports`. El trabajo de Linux verifica sin anfitrión los cambios de estado guardado de ambos dispositivos.

La prueba de macOS con el mismo producto AUv3 usa la comprobación de ocho archivos con dos instancias de un componente AU. Las distingue por los ID de canal y de dispositivo guardados. Un paquete sintético con dos dispositivos del mismo producto en un canal también prueba el intercambio de vinculaciones.

<a id="effect-roots"></a>
<a id="find-vst3-and-clap-in-selected-folders"></a>
### Encontrar VST3 y CLAP en carpetas seleccionadas

Después de instalar un efecto perdido, escanee las raíces locales absolutas y confiables del host
en el hilo de control. `scan_effect_roots(roots)` devuelve un `EffectScan` sin
ejecutando cualquier módulo. El anfitrión decide qué candidatos exactos confía.
Pase un mapeo de registros aprobados a fábricas de trabajadores de cero alcance.
Sólo el [inventory](#effect-discovery) El paso comienza a los trabajadores.

```python
from effect_roots import scan_effect_roots

scan = scan_effect_roots(installation_roots)
if scan.issues:
    raise ValueError(scan.issues)
approved = {item: factory_for(item.path) for item in scan.candidates if host_approves(item)}
inventory = scan.inventory(approved)
result = host.recover("lead", inventory, expected_revision=reviewed_revision)
```

| Stage | Observación de los rehenes |
| --- | --- |
| Scan | Un candidato por camino, incluyendo las raíces superpuestas. Un paquete es un candidato. |
| Approve | Cada registro se une a la ruta, formato y un SHA-256 digesto de nombres de archivos relativos prefijados por longitud, tamaños y contenidos. |
| Probe y carga | Revise antes de que cada trabajador comience. Un archivo cambiado requiere un nuevo escaneo y aprobación. |
| Recover | Coincide con el formato en vivo y el ID de producto. Renovar las subvenciones después del éxito. |

El escaneo rechaza los enlaces y los puntos de reprensión de Windows. Los escaneos incompletos no pueden crear
un inventario. Los límites son 64 raíces, 16.384 entradas de directorios, 16 niveles de directorio
incluyendo cada raíz, y por candidato 4.096 descendientes, profundidad 24 y 512 MiB.
Use directorios locales estables. Los cheques de ingestión no pueden prevenir un cambio concurrente
entre verificación y carga. El anfitrión sigue siendo responsable de la confianza en código,
firma de cheques, permisos y aislamiento laboral.

- Japonés Explore la carpeta especificada y enumere al candidato.Lea sólo a los candidatos permitidos por el anfitrión y pida re-búsqueda y re-autorización si el contenido cambia.
- English Se enumeran las carpetas indicadas. Solo se cargan candidatos autorizados. Si cambia el contenido, volver a buscar y autorizar.
- Escaneo sólo carpetas seleccionadas y carga de candidatos autorizados. Rescata y reautoriza después de un cambio.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_effect_roots.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

<a id="effect-discovery"></a>
<a id="find-saved-effects-in-the-host-inventory"></a>
### Encontrar efectos guardados en el inventario del huésped

Un host puede abrir un proyecto mixto VST3/CLAP mientras que un efecto falta y
reiniciar después de la instalación. Pase sólo fábricas de confianza, autorizadas por el anfitrión. Cada uno
fábrica no toma argumentos y devuelve un administrador de contexto para un trabajador fresco.
Las sondas anfitrionas cada candidato una vez y comprueba el formato y el ID de producto de nuevo
al cargar cada ranura. No se ejecuta ningún camino del proyecto.

```python
inventory = EffectInventory(authorized_factories)
with open_discovered_session(store, bindings, inventory, views, allow_instance, allow_parameter) as host:
    print(inventory.failures, host.unresolved)
    if "lead" in host.unresolved:
        revision = host.sync.project_revision
        updated = EffectInventory(rescan_authorized_factories())
        result = host.recover("lead", updated, expected_revision=revision)
        if result == "recovered":
            print(host.session.list_instances())
```

| Observation | Resultado |
| --- | --- |
| Probe falló | Marca de fábrica y tipo de excepción en `inventory.failures` |
| Cero o múltiples coincidencias exactas | `not-found` o `ambiguous` |
| El trabajador no puede iniciar o reportar una identidad diferente | `load-failed` o `identity-changed` |
| Una coincidencia verificada, revisión actual | `recovered` con una nueva sesión y Sincronización de Proyectos |

Las ranuras sin resolver siguen [Falta de manejo de los efectos](#missing-effects). Un escalón
La revisión aumenta RuntimeError. Los errores del estado salvados se propagan. Renovación del éxito
todos los subsidios de acceso. En caso de salida contextual todos los trabajadores y suscripciones propiedad cierran.
El anfitrión suministra a los candidatos de descubrimiento y decide qué código es de confianza.
Este ejemplo no enumera directorios del sistema ni certifica a terceros DAWs.

- Japonés Sólo el equipo que el formato y el ID de producto son únicos se recuperará.Informe cambios de producto durante la duplicación y carga, y mantenerlos sin conexión.Re-enable la conexión después de la recuperación.
- English Solo se recuperar una sola medida de formato e identificador entre los candidatos autorizados. Los duplicados o cambios de identidad quedan sin conectar. Renueve los permisos tras recuperar el efecto.
- Restaurar sólo un formato único autorizado y un partido de producto. Mantenerse fuera de línea en duplicados o cambiado de identidad. Reautorizar después de la recuperación.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_discovered_effects.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

[macOS 15 Verificación de efectos explícitos de reemplazo y falta](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51041607490/job/157590904846)

<a id="missing-effects"></a>
<a id="open-ostfp-with-unavailable-effects"></a>
### Open OSTFP con efectos no disponibles

Cuando un trabajador no puede ser cargado, pase `None` para ese caso y proporcionar explícitamente
`DeviceBinding` entradas para cada ranura. Inspección `session.unavailable_effects` sobre el
hilo de control de host de confianza. Cada informe inmutable identifica la instancia, el canal,
dispositivo, formato, producto, activo estado guardado y SHA-256, y el archivo es real
`on_unavailable` preferencia. Reporte DSP perdido al usuario. No hay sonido de retroceso
Recibido. Los dispositivos perdidos no reciben subvenciones de parámetro o valores de ganancia fabricados.
La vista del proyecto conserva los datos originales. Las uniones inválidas o inactivas plantean una excepción
al abrir el proyecto. Reabrir si el dispositivo que falta cambia externamente.

```python
session, sync = open_saved_plugin_session(
    project_id, {"lead": None, "backing": backing}, store, views,
    allows_instance, allows_parameter, bindings=bindings)
for effect in session.unavailable_effects:
    print("DSP unavailable", effect.device_id, effect.plugin_id, effect.on_unavailable)
session, sync = session.replace_saved_instance(
    "lead", None, loaded_worker, expected_revision=sync.project_revision)
```

| Correción de referencia de Windows y macOS | Controles disponibles | Revisión guardada |
| --- | --- | --- |
| Lead desaparecido, editar el respaldo, deshacer y editar de nuevo | Backing | 1 → 4 |
| Reabrir sin trabajar | None | 4 |
| Rechazar un ID de producto incorrecto, luego restaurar el plomo | Lead | 4 |
| Restaurar el respaldo y renovar todas las subvenciones | Both | 4 |

Cada éxito [replacement](#saved-replacement) requiere subvenciones frescas.
Sólo se cubren los efectos activos con estado ligado. La prueba de referencia inyecta falta
trabajadores y ejercicios las tres preferencias guardadas con ambos formatos nativos.
Compara el estado de cada dispositivo y PCM estéreo después de la recuperación.

- El equipo no legible japonés mantiene el estado de almacenamiento y designación, e informa que el host no está disponible.Otros dispositivos pueden ser editados.Reactivar la conexión cada vez que se recupera.No se genera audio sustituto.
- Español El anfitrión informa de cada efecto ausente y conserva su estado y preferencia. Permite editar los demás y renueva los permisos tras cada recuperación. No géneros audio sustitutivo.
- Reportar efectos perdidos y preservar el estado y las preferencias. Otros dispositivos siguen editables. Reautorizar después de cada recuperación. No se genera ningún audio sustituto.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_unavailable_effects.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_unavailable_effects.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="saved-replacement"></a>
<a id="replacing-one-worker-in-a-saved-ostfp-session"></a>
### Replacing one worker in a save OSTFP session

Utilice esto cuando un anfitrión necesita recargar un efecto de su estado salvado mientras que el otro
El trabajador permanece abierto. Sobre el hilo de control, llame a la sesión devuelta por
`open_saved_plugin_session` con el trabajador actual y un trabajador separado, preparado
trabajador para el mismo formato y producto.

```python
session, sync = session.replace_saved_instance(
    "lead", old_worker, new_worker, expected_revision=catalog["projectRevision"])
```

El anfitrión posee vidas de trabajadores. Cierra al trabajador jubilado después del éxito. Un éxito
handoff cierra el antiguo Project Sync y **Todos todos** subsidios al cliente. Subscríbete y subvención
volver a acceder utilizando la sesión y sincronización devueltas. La revisión guardada se mantiene sin cambios.
La nueva sesión comienza en la revisión 1 con una nueva identidad y la historia vacía de Undo.
Las revisiones y los ahorros conflictivos aumentan RuntimeError. Errores de carga o validación
propagar. Sobre el fracaso descartar al candidato y refrescar la sesión original.
Esta fijación de un solo escritor mantiene el dispositivo encuadernado y el producto sin cambios.

| Operation | Revisión guardada | Revisión del período de sesiones |
| --- | --- | --- |
| Editar el plomo | 2 | 2 |
| Recargar el plomo de OSTFP | 2 | 1 |
| Editar y deshacer ambos dispositivos | 6 | 5 |
| Reinicie ambos y rechace la vieja propuesta | 6 | 1 |

- Recargar el mismo producto guardado y mantener el otro dispositivo en funcionamiento. Reautorizar todas las conexiones después de cambiar. Rechazar el interruptor si se guarda otra edición durante la preparación.
- English Se recarga el mismo producto sin cerrar el otro dispositivo. Se renuevan todos los permisos. Si se guarda otra edición durante la carga, se cancela la sustitución y se conserva la opción des hacer esa edición.
- Recargar el mismo producto guardado mientras mantiene activo el otro dispositivo. Reautorizar todas las conexiones y rechazar ediciones simultáneas durante la carga.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_saved_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_saved_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="live-replacement"></a>
<a id="live-vst3-and-clap-replacement"></a>
### Reemplazo en vivo VST3 y CLAP

`ReferencePluginSession.replace_live_instance(instance_id, expected_backend, replacement, *, expected_revision)`
corre en el hilo de control de host de confianza. Pase el ID de ranura actual, objeto de backend exacto,
un backend preparado separado y la última revisión del proyecto observada. Sólo un
`replaced` el resultado transfiere el enrutamiento y devuelve la nueva revisión. El anfitrión posee
ambas vidas. Cierra el backend retirado después del éxito. Al negarse, manténganse
actual backend y refrescar el catálogo antes de volver a intentarlo. Utilice una nueva subvención para cliente
para el reemplazo. Este ejemplo excluye los diseños persistentes, Project Sync,
transacciones globales de mezcla y llamadas en tiempo real.

| Revisión del proyecto | Observación del anfitrión de referencia |
| --- | --- |
| 1 → 2 | Editar ganancia de plomo y previsualizar un segundo cambio. |
| 2 → 3 | Reemplazar con estado idéntico. Los clientes existentes pierden sólo el acceso directo. Incluso un cliente fresco no puede aplicar la antigua propuesta o deshacer la edición antigua. |
| 3 → 7 | Editar y deshacer el respaldo, luego liderar. Tanto los estados nativos como las salidas PCM coinciden con sus propias bases de referencia. |

- Reemplazar un dispositivo elimina sólo esa ranura de las conexiones existentes. Incluso después de la reautorización, las viejas propuestas y las solicitudes de Undo siguen siendo inválidas.
- Español Al sustituir un efecto, los clientes pierden acceso solo a esa atracción. Un permiso nuevo tampoco permite reutilizar la propuesta ni des hacer el cambio anterior. Se comprueban ambos estados y señales sin persistencia ni sincronización.
- El reemplazo revoca el acceso sólo a la ranura afectada. La reautorización no revive propuestas de estancamiento o Undo.

Windows x64 · [Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51011253238/job/157487863558)

Ejecute cada dispositivo desde la raíz del repositorio con su sonda ejecutable y módulo.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_live_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_live_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="clap-pair"></a>
<a id="clap--two-instances-on-one-channel"></a>
### CLAP · Dos instancias en un canal

[verificación de macOS 15](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616050) · [Flujo de trabajo de Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616241) · [Source](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/49cea713cdf3694324d4dffdf06a24982a3f07fc)

El funcionamiento local de Windows x64 también pasó con `--direct-ostfp` antes del camino de la sonda. Cada Windows ejecuta de forma independiente reinterpretó ocho observaciones OSTFP guardadas. Los dos cheques utilizan procesos obreros separados para la persistencia y un proceso nativo para el aislamiento de los módulos compartidos.

Utilice el mismo efecto de ganancia para averiguar que cambios de una sola dirección y Deshacer no afectará el estado de audio y almacenamiento del otro.Real DAW y plug-ins comerciales no se verifican.

Use dos instancias del mismo efecto de ganancia. Un proceso prueba muestras estéreo y estado después de ediciones, ediciones inversas y destrucción de hermanos. El adaptador OSTFP utiliza dos procesos obreros aislados. Comproba dos IDs de dispositivo en un canal de producción compartido a través de reiniciar. Los DAWs externos y los plug-ins comerciales permanecen sin prueba.

Dos instancias del mismo efecto de penetrar un canal. Se comprueban el audio estéreo y el estado por separado en un proceso. Dos procesos verifican la reapertura de OSTFP y la función deshacer.

Dos casos de ganancia en un canal mantienen estados separados. Prueba el estéreo y el aislamiento en un proceso, luego reabrir OSTFP y deshacer en dos procesos separados.

| Action | Ganancia de plomo | Ganancia de respaldo |
|---|---:|---:|
| Abrir | 75% | 50% |
| Objetivo de aplicación | 25% | 50% |
| Apply backing | 25% | 25% |
| Undo de respaldo | 25% | 50% |

Construir el módulo de ganancia CLAP y `portable_dsp_clap_test` de `sdk/portable-dsp/examples/clap`. Corre desde la raíz del repositorio con Python 3.12. Establecer PROBE y MODULE a las rutas ejecutables y de módulos y utilizar un directorio no utilizado para pruebas.

```sh
"$PROBE" "$MODULE" --gain-pair
export PYTHONPATH=sdk/python/src
checker=examples/sdk/tools-editing/check_parameter_checkpoint.py
set -- --require-saved-ostfp --require-device-bindings --require-instance-scope --require-device-isolation --artifacts pair-exports
python3 "$checker" --clap-pair-fixture "$@" --host-build "CLAP pair" --evidence pair.json \
  --host-adapter python3 examples/sdk/tools-editing/clap_pair_checkpoint_adapter.py "$PROBE" "$MODULE"
python3 "$checker" --verify-evidence pair.json --expect-fixture clap-pair "$@"
```

Los cheques de par rechazan un producto mixto, formato inesperado, dispositivo aliado o canal diferente antes de editar. Utilice la fijación mixta para una combinación VST3 y CLAP.

En Windows, `--vst3-pair-fixture` con `vst3_pair_checkpoint_adapter.py VST3_PROBE VST3_MODULE` prueba dos instancias del mismo producto VST3 en un canal guardado de Production. Usa las mismas opciones de archivo y aislamiento de dispositivo que en la prueba mixta, y añade `--expect-fixture vst3-pair` al verificar la evidencia registrada.

CI registra el SHA completo con `--source-commit`. Para repetir la comprobación local, usa el commit registrado y pasa su SHA completo con `--verify-evidence`. El verificador coteja ese SHA y la identidad de su propio archivo con el informe. Los informes anteriores pueden verificarse sin esta opción.

Para verificar dispositivos guardados, añade `--require-device-bindings`. El host de referencia incluye `savedDevice.channelId` y `savedDevice.deviceId` en el listado de instancias seleccionadas. Deben identificar dispositivos guardados distintos y conservar su vínculo tras reiniciar. El mismo producto puede aparecer dos veces en un solo canal.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence checkpoint-trace.json
```

<a id="check-saved-devices-in-an-independent-host"></a>
<a id="run-the-saved-device-check-against-a-daw-adapter"></a>
#### Ejecutar la comprobación de dispositivos guardados con un adaptador DAW

Para la prueba de VST3 y CLAP, prepare un proyecto DAW aislado en la ruta de guardado, con una ganancia VST3 mono en la ruta lead y una ganancia CLAP estéreo en backing. Sus valores iniciales son 75 % y 50 %, respectivamente. El verificador selecciona las ganancias por sus ID del catálogo y las cambia al 25 %. Use las señales de referencia y capture el PCM de cada ruta del DAW antes del procesamiento máster.

```text
lead     [ 1, -0.5,  0.25, 0]
backing  [ 1, -0.5,  0.25, 0] (L)
         [-1,  0.5, -0.25, 0] (R)
```

Mantenga separados los ID de instancia y los ID de canal y dispositivo guardados. En cada conexión, resuelva `savedDevice` desde el proyecto real y devuelva el listado actual antes de aceptar una edición. Emita `OSTF_PCM` y `OSTF_SAVED` por el error estándar a partir del estado observado. Las comprobaciones en vivo y sin conexión cotejan los mismos ID, PCM, revisiones de guardado y huellas de los archivos.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --require-instance-scope --require-device-bindings --require-saved-ostfp --evidence daw-checkpoint.json --host-build DAW_BUILD --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence daw-checkpoint.json --expect-fixture vst3-clap --require-instance-scope --require-device-bindings --require-saved-ostfp
```

Este procedimiento mide las dos rutas de ganancia y su estado guardado. Para acreditar la interoperabilidad de un DAW independiente, registre junto con la traza medida la compilación del DAW, el adaptador, los plug-ins y el proyecto de prueba.

[Compilar el ejemplo CLAP de Portable DSP](../../../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="control-vst3-and-clap-from-one-client"></a>
<a id="use-one-client-for-vst3-and-clap"></a>
### Operar VST3 y CLAP desde un mismo cliente

Con el mismo comando `--clap`, una sesión abre ambos módulos. El cliente enumera las instancias visibles, lee el catálogo tipado, previsualiza y confirma el cambio, vuelve a leer la ganancia y pide Undo para la instancia elegida. Usa el mismo sobre de propuesta en ambos formatos. Las ganancias llegan al 25 % y Undo restaura los bytes originales de cada instancia. El dispositivo ajeno al cambio conserva su estado. La revisión compartida vuelve obsoleta una propuesta anterior aunque haya cambiado otra instancia. Se rechazan instancias ocultas, peticiones dirigidas a otra instancia y Undo con permiso de escritura revocado.

Cada adaptador de prueba declara la ganancia lineal con `semantic.id: gain.linearMultiplier`, `source: adapter` y `unit: percent`. El cliente localiza así el control en el catálogo autorizado y usa el ID devuelto para la propuesta. Cada adaptador aplica su conversión nativa. Un control desconocido puede omitir esa semántica.

Si coinciden los dos dispositivos, el cliente debe elegir una instancia antes de crear la edición. El descubrimiento conserva ambos estados nativos y la revisión del proyecto. Un cliente de solo lectura no puede crear una propuesta mediante este flujo.

La prueba simula que el adaptador cambia el ID del catálogo de `gain` a `output-gain` tras la vista previa. El complemento activo conserva su ID nativo. El host devuelve `catalog-changed` si cambió la revisión y `denied` cuando el ID anterior pierde su permiso. Ningún caso escribe en el complemento. El adaptador vuelve a comprobar la revisión al enviar la operación, incluso si cambió después de la verificación del host. El cliente relee el catálogo, crea otra propuesta y verifica la edición y Undo.

Si el adaptador reasigna el parámetro después de confirmar el 62,5 %, Undo con el catálogo anterior conserva el estado nativo y la revisión. Una propuesta nueva establece el 12,5 %. Su Undo restaura exactamente el estado del 62,5 % en ambos formatos.

La prueba abre un editor, un mezclador y un cliente de solo lectura con la misma revisión del proyecto. El editor ve un dispositivo y el mezclador ve ambos. Los dos clientes con permiso de edición pueden usar el mismo ID de solicitud para la misma instancia VST3 y recuperar solo su propio resultado. Cada cliente puede deshacer su última edición apta para Undo. Desconectar el editor limitado revoca su descubrimiento, catálogo, propuestas, recibos y Undo. El mezclador aún puede leer y editar ambos dispositivos.

Cada cliente se vincula a una suscripción de Project Sync. Si el host cambia el editor VST3 a solo título, el identificador anterior pierde el acceso a la lista de dispositivos, la edición, los recibos y Undo. Una conexión nueva no recupera los recibos retirados. El otro cliente sigue suscrito, lee las ganancias confirmadas y puede editar CLAP. Las revisiones confirmadas se publican por la ruta de control del host.

El host publica las ganancias confirmadas durante Apply y Undo, antes de devolver el resultado. Las vistas previas, las propuestas obsoletas y la recuperación de recibos no reconstruyen la vista. Si la captura de la vista falla temporalmente, el cliente recibe que el cambio nativo se aplicó y la publicación sigue pendiente. El host reintenta publicar antes de confirmar otro cambio.

Si el cliente se desconecta durante una lectura nativa, la referencia descarta la respuesta de catálogo y rechaza la vista previa, Apply, la recuperación del recibo o Undo. La escritura rechazada conserva el estado y la revisión. El host de confianza mantiene su Undo. Las pruebas Windows para ambos formatos inyectan una desconexión después de una lectura, incluida la segunda lectura anterior a Apply.

El adaptador de tuberías JSON comprueba el estado de conexión antes de procesar cada trama y de nuevo justo antes de que el anfitrión escriba. Si detecta una desconexión en cualquiera de esos puntos, descarta la solicitud y revoca los permisos del cliente. Una confirmación completada antes de la desconexión sigue siendo visible. La conexión nueva puede leer el proyecto actual, pero no recuperar el recibo de la anterior ni usar su entrada de Deshacer.

Con una publicación pendiente de Project Sync, repetir el mismo ID y los mismos bytes confirmados devuelve el resultado aplicado con `sync: pending`, sin una segunda escritura. Los cambios nuevos y Undo confirmado esperan la publicación. Tras publicar, el mismo recibo vuelve sin el indicador de espera.

La referencia Python `ReferenceParameterClient` vincula al cliente con el ámbito concedido por el host. `list_instances()` y `read_catalog(instance_id)` descubren los controles. `preview_change(instance_id, proposal)` verifica los mismos bytes de la propuesta que `apply_change(instance_id, proposal)` presenta a la función de confirmación del host. Si se rechaza la confirmación, devuelve `confirmation-declined`. Tras la aprobación, el host vuelve a comprobar su permiso y la propuesta. `undo_change(instance_id)` también pide confirmación al host y exige la revisión de proyecto que se revisó. Si otro cliente confirma una edición mientras se muestra la confirmación, la operación de deshacer devuelve `stale`. `close()` revoca el acceso de ese cliente. La prueba `--clap` verifica esta interfaz local con los módulos nativos de ambos formatos.

Para recuperar una respuesta de Apply perdida, pasa un `request_id` elegido por el cliente a `apply_change` y llama a `read_change_receipt(instance_id, request_id)` desde la misma conexión activa. El recibo registra la revisión y el valor confirmados, incluso tras deshacer el cambio. La consulta no pide confirmación, vuelve a aplicar la propuesta ni publica una vista. `sync: pending` indica que la edición se confirmó y falta publicar la vista. Reintentar con los mismos bytes e ID devuelve el recibo. Si cambian los bytes, se devuelve `request-id-conflict`. Otro cliente no puede leer el recibo. El cliente original pierde acceso al revocarse su permiso de lectura o escritura o al cerrarse la conexión.

La referencia con tuberías locales ejecuta el cliente en un proceso separado. Ejecuta `python examples/sdk/tools-editing/check_parameter_pipe.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` con los mismos módulos nativos. El host inicia el cliente con dos tuberías binarias y vincula la conexión a un permiso. Se intercambia un mensaje JSON UTF-8 por línea, con un límite de 128 KiB incluida la nueva línea. El cliente envía `method` y, según la operación, `instanceId`, `requestId` y la propuesta original como cadena JSON. Las operaciones son `list-instances`, `read-catalog`, `preview-change`, `apply-change`, `read-change-receipt` y `undo-change`. El host proporciona la confirmación. Una línea incompleta o demasiado larga cierra la conexión. Si el proceso gestionado termina durante la confirmación, se revoca el permiso antes de escribir. Es un protocolo local de referencia.

El canal de referencia y MCP anuncian un esquema de respuesta para descubrir instancias. La lista incluye el ID de cada instancia visible, su formato nativo y el ID del complemento. Una lista vacía es una respuesta válida. El verificador externo también acepta anfitriones anteriores que omitan este esquema.

Antes de pedir una edición, la prueba de referencia comprueba que el ID de instancia, el formato nativo y el ID de complemento de cada catálogo coincidan con el descubrimiento. En la prueba con dos dispositivos, ambos catálogos iniciales deben describir el mismo proyecto y su misma revisión.

El mismo comando repite la edición desde un proceso Node.js conectado al mismo host. Primero compila el SDK TypeScript con `npm run build` en `sdk/typescript`. Node.js analiza ambos catálogos tipados y codifica sus propias propuestas con el SDK. Python y Node.js usan el ID de petición `gain` en el mismo proyecto, con permisos y recibos separados por conexión. El cliente Node.js comprueba que repetir los mismos bytes recupera su propio resultado, que cambiar los bytes produce un conflicto y que deshacer restaura el estado nativo en ambos formatos.

Una conexión nueva puede empezar con `{"method":"describe"}`. La respuesta identifica `ostf-tools-parameter-pipe`, indica `revision` y `maxFrameBytes` y devuelve un JSON Schema para la petición de cada método en `methods[].inputSchema`. `hostConfirmation` señala los métodos que requieren aprobación del host para una edición nueva. `proposalCapabilities` se puede pasar a la API de negociación de Tools del SDK. Esta descripción corresponde al protocolo de la tubería. Enumera las instancias y lee el catálogo de cada una para conocer los permisos actuales. Un cliente de solo lectura puede descubrir `apply-change` y el host rechazará su edición.

El adaptador opcional de MCP por entrada y salida estándar expone estas operaciones como herramientas `ostf_*`. Obtiene sus esquemas de entrada del contrato de la tubería y comparte su validación. Ejecuta `python examples/sdk/tools-editing/check_parameter_mcp.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` en un entorno con las [dependencias opcionales de MCP](../../../../../../sdk/portable-dsp/examples/standalone/requirements-mcp.txt). Un cliente JSON-RPC separado descubre e invoca las herramientas. El host de referencia carga los módulos, concede los permisos y decide si confirma la aplicación o la reversión. El adaptador devuelve el resultado del host como contenido estructurado de MCP. La prueba usa el host de ejemplo y la entrada y salida estándar locales. [Protocolo de herramientas MCP](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)

La prueba de permisos mixtos por MCP mantiene visibles ambos dispositivos nativos en una sola conexión. Rechaza Preview y Apply en el dispositivo CLAP de solo lectura, y luego aplica y deshace la edición de VST3. Comprueba que el parámetro CLAP y el estado nativo del plug-in se conservan mientras avanza la revisión del proyecto.

Otra prueba MCP cambia un dispositivo a solo lectura durante la confirmación del anfitrión. Si el permiso se reduce durante Apply, no se escribe ni se crea una revisión, un recibo o una acción de deshacer. Si se reduce durante Undo, se conservan la edición previa y su revisión. El dispositivo sigue siendo legible en ambos casos.

Si el valor del dispositivo cambia manualmente durante la aprobación, el cliente recibe `isError: true` con `structuredContent.status: "stale"` y el mismo resultado en el contenido de texto. La prueba vuelve a leer ambos catálogos y comprueba que la propuesta rechazada no produjo comprobante de aplicación ni entrada de Undo.

```mermaid
flowchart LR
    Agent["MCP client"] -->|"tools/list · tools/call"| Adapter["MCP stdio adapter"]
    Adapter -->|"OSTF Tools"| Host["OSTF Tools host"]
    Host --> VST3
    Host --> CLAP
```

Ejecuta `python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` para comprobar cancelaciones y llamadas simultáneas. Si el host observa una cancelación o una desconexión antes de la escritura nativa, la impide. Si la cancelación llega después de confirmar el cambio, este se conserva y el mismo cliente conectado puede consultar el recibo de Apply. El adaptador evita una segunda respuesta a la solicitud MCP cancelada. Dos llamadas simultáneas con el mismo ID de operación y los mismos bytes de propuesta comparten el resultado confirmado. [Cancelación en MCP](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/cancellation)

Una integración con un DAW puede pasar `run_on_host(operation, is_cancelled)` a `serve_parameter_mcp`. El ejecutor programa `operation()` en el hilo de control del DAW y devuelve el resultado al finalizar. Un diálogo de confirmación del host puede consultar `is_cancelled()` para cerrar una solicitud cancelada. El adaptador comprueba la cancelación antes de la escritura nativa y programa el cierre de la sesión en el mismo hilo. Ejecuta `python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py --scheduled VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` para probar el contrato con un hilo de control de referencia.

Ejecuta `python examples/sdk/tools-editing/check_parameter_mcp_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` para probar también los puntos de guardado de OSTFP desde el mismo hilo de control. Se comprueban el diario de reversión y WAL de SQLite. Cancelar después de preparar un cambio y antes de guardarlo restaura el estado nativo provisional y conserva el archivo anterior. Si se cancela después del guardado confirmado, el archivo se conserva y el resultado se puede consultar en la misma conexión MCP. Ambos módulos vuelven a abrirse al 25 % y los bytes del Score y del WAV permanecen intactos. Cancelar una reversión preparada conserva la edición guardada. Una reversión confirmada restaura el archivo exacto anterior a esa edición.

La prueba de guardado por MCP reinicia el proceso anfitrión tras una aplicación interrumpida que no se puede revertir. La sesión reabierta carga el último OSTFP confirmado, comprueba que la escritura interrumpida carece de recibo de éxito y rechaza propuestas destinadas a la sesión cerrada. Una propuesta dirigida a la nueva sesión puede guardarse y deshacerse tomando como base el mismo archivo confirmado.

Una reversión interrumpida tiene su propia identidad de recibo persistente. Si nunca se confirma, el anfitrión reabierto conserva la aplicación anterior y su punto de control. El recibo de la aplicación permanece en el almacenamiento, mientras que los dos ID de solicitud de la sesión MCP cerrada no aparecen en la conexión nueva.

Un guardado posterior puede adelantar a una aplicación confirmada antes de que llegue su respuesta. La referencia MCP conserva los recibos persistentes exactos de ambos guardados. Si falla también la restauración del dispositivo nativo, el cliente debe reabrir. La reversión de la aplicación anterior no puede sobrescribir el punto de control más reciente.

Si la recuperación exige reabrir el proyecto y la restauración nativa se completa, la referencia conserva el último catálogo publicado y rechaza escrituras y vistas previas nuevas en todas las instancias del proyecto. Al reabrir se puede leer el último punto de control y crear propuestas para su revisión actual.

En proyectos guardados, el anfitrión de referencia vuelve a comprobar el permiso justo antes de confirmar Apply o Undo. Si se revoca la escritura durante la preparación, restaura el estado nativo anterior y conserva el OSTFP guardado byte por byte, su revisión y el historial de deshacer.

La prueba también revoca el permiso después de que SQLite registre el plan de deshacer y antes de confirmar la edición. El plan solo se puede usar con el recibo de guardado correspondiente. Cuando el anfitrión restablece el permiso de escritura, la misma solicitud se puede confirmar sobre la revisión que se conservó.

Mientras una solicitud MCP para cambiar VST3 espera aprobación, otra sesión cliente del mismo host confirma un cambio de ganancia CLAP de 50% a 12.5%. La solicitud MCP devuelve `stale` y no genera comprobante. El comprobante CLAP queda en la sesión que confirmó el cambio. Al reabrir se recupera 12.5%, y el Undo de ese cliente restaura exactamente los bytes anteriores del OSTFP.

Para recuperar una respuesta de Undo, envía `instanceId`, `requestId` y `projectRevision` juntos en `undo-change`. Usa la revisión de la edición que quieres deshacer. Tras confirmar Undo, consulta `read-change-receipt` con su ID en la misma conexión. Reintentar con el mismo ID y revisión recupera el resultado original aunque ya se haya guardado otra edición. Reutilizar el ID con otra revisión o para Apply devuelve `request-id-conflict`. Si el Undo interrumpido no llegó a guardarse, no hay recibo. Las peticiones con solo `instanceId` conservan la reversión inmediata.

En macOS, compila el host de prueba con `xcrun clang++ -std=c++17 examples/sdk/tools-editing/au_mixer_probe.cpp -framework AudioToolbox -framework CoreFoundation -o /tmp/ostf-au-mixer` y ejecuta `PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_mixer.py /tmp/ostf-au-mixer`. La referencia abre el Multichannel Mixer integrado de Apple, enumera su parámetro de volumen y lo cambia del 100 % al 25 % a través de OSTF Tools. Comprueba si la lista de propiedades nativa restaura la ganancia en una instancia nueva. También verifica la reaplicación explícita del valor guardado en una instancia nueva. Deshacer devuelve la ganancia al 100 %. La prueba cubre la ruta de control de una Audio Unit del sistema. [Multichannel Mixer de Apple](https://developer.apple.com/documentation/audiotoolbox/kaudiounitsubtype_multichannelmixer)

El mismo comando de AU también procesa por completo sin conexión una señal fija mono Float32 a 48 kHz. Compara las muestras con la ganancia inicial, tras cambiarla al 25 %, tras reaplicar el valor guardado en un nuevo mezclador y al deshacer. Tras cuatro bloques de 512 muestras, macOS midió `[0.125, -0.0625, 0.03125, -0.125]` al 25 % para la entrada `[0.5, -0.25, 0.125, -0.5]`. La reaplicación reprodujo la salida editada y deshacer restauró la salida inicial. [AudioUnitRender de Apple](https://developer.apple.com/documentation/audiotoolbox/audiounitrender%28_%3A_%3A_%3A_%3A_%3A_%3A%29)

La prueba de AU también guarda la ganancia inicial en un OSTFP. En `automation[]`, el documento Production identifica el dispositivo AU y el ID de parámetro con su ámbito y guarda un punto escalonado numérico en el tick de origen 0. Una ganancia del 25 % se guarda como el valor normalizado `0.25`. La prueba reabre el paquete, comprueba las identidades del complemento y del parámetro y aplica el valor guardado a un mezclador nuevo. Se guarda un punto de automatización inicial. El estado nativo es opcional y el ejemplo omite `stateAssetId`.

La prueba de AU reabre un punto de ganancia del 25 % en el tick de origen 16 y lo asigna a la muestra exacta 375 a 48 kHz. La prueba nativa programa el evento antes de renderizar e informa del estado de AudioToolbox, del primer cambio de PCM y de las desviaciones con respecto a un escalón inmediato.

El mezclador Multichannel Mixer de Apple aceptó el evento y devolvió un valor del 25 %. El audio empezó a cambiar en la muestra 376 y 137 muestras del bloque difirieron del escalón inmediato en la muestra 375. La prueba deja sin verificar la reproducción del escalón con precisión de muestra. [Medición en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

En un renderizado de 4096 muestras con un solo evento, la salida coincidió con la forma de onda al 25 % desde la muestra 1536 hasta el final con una tolerancia absoluta PCM de 0,000001. [Medición ampliada en macOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

Para esta prueba de AU, el catálogo común permite cambiar la ganancia de inmediato. La validación acepta un cambio inmediato al 25 % y deniega el mismo cambio programado en la muestra 375.

La prueba de AUv3 registra una unidad en el mismo proceso y utiliza el mismo host común. Edita y deshace la ganancia en la dirección `9007199254740993` y comprueba que la de la dirección `1` se mantiene. Ambas comparten los 32 bits inferiores. La prueba cubre el control de parámetros.

El cliente Node.js lee el catálogo de AUv3 con el SDK de TypeScript y devuelve una propuesta de edición inmediata al host de referencia Python. El host compara su contenido con la propuesta del SDK de Python y aplica la solicitud de Node.js a la ganancia indicada.

La misma prueba abre dos instancias con IDs de producto, direcciones y valores iniciales idénticos. Se rechaza aplicar la propuesta de la primera instancia a la segunda, que conserva sus valores y carece del recibo y la operación de deshacer de la primera.

La prueba AUv3 procesa una entrada mono Float32 fija a 48 kHz en cada instancia. La vista previa conserva ambas salidas al 75 %. La aplicación cambia la salida seleccionada al 25 % y Deshacer restaura el 75 %. La otra salida se mantiene al 75 %.

El proyecto de prueba AUv3 guarda la misma dirección de parámetro de 64 bits en dos dispositivos de Production distintos en el tick de origen 0. Tras cambiar el punto de mix al 25 %, la prueba reabre el OSTFP y aplica ese valor a la instancia asignada. El punto guardado y la salida del otro dispositivo permanecen al 75 %.

Otra prueba de AUv3 captura fullStateForDocument como una lista de propiedades binaria y recupera esos mismos bytes del recurso de estado del dispositivo en OSTFP. Un proceso nuevo recibe el estado. La prueba compara los dos parámetros, el PCM sin conexión y la salida de la otra instancia.

Las mismas llamadas de sustitución de estado admiten el formato `au`. La prueba AUv3 sustituye solo el recurso vinculado al dispositivo elegido y compara byte por byte los OSTFP completos de TypeScript y Python antes de restaurar el estado seleccionado en un proceso nuevo.

La prueba de guardado de AUv3 usa los modos DELETE y WAL de SQLite. Otra conexión comprueba el OSTFP guardado tras Aplicar y el archivo original exacto tras Deshacer. El host renderiza ambos dispositivos al preparar la vista de Project Sync para comprobar el PCM de cada revisión guardada.

La prueba de interrupción detiene Aplicar cuando el audio llega al 25 % y se guarda el plan de Deshacer, y detiene Deshacer cuando el audio vuelve al 75 %. Ambas interrupciones recuperan el último audio confirmado, conservan el proyecto guardado y no publican un recibo nuevo. Después, se vuelve a intentar cada operación con su ID original.

La prueba AUv3 también simula la pérdida de la respuesta de SQLite después de que otra conexión vea la revisión confirmada y su recibo. El host recupera de los datos guardados los resultados de Aplicar y Deshacer. Reintentar con los mismos ID mantiene la revisión del archivo y ambas salidas de audio.

Con las dependencias opcionales de MCP, ejecute python examples/sdk/tools-editing/check_saved_au_mcp.py AU_PARAMETER_TREE_PROBE para probar el host AUv3 con guardado desde otro proceso. El cliente cancela las respuestas de Aplicar y Deshacer tras confirmar la escritura, y recupera los recibos y reintenta en la misma conexión.

La prueba MCP de guardado de AUv3 mantiene visible la segunda instancia con acceso de solo lectura. Comprueba que rechazar una edición no genera solicitudes de aprobación ni recibos, y que la segunda instancia conserva sus valores, estado nativo y audio al guardar y deshacer la edición de la primera.

La prueba MCP de AUv3 revoca el acceso a la instancia editada y comprueba que la otra sigue visible. Un servidor nuevo abre el mismo punto guardado de SQLite con un ID de proyecto activo nuevo. La conexión nueva carece de los recibos y del Deshacer anteriores, y la propuesta anterior apunta a un proyecto cerrado.

Otra prueba AUv3 programa un escalón guardado en el tick de origen 16, que corresponde a la muestra 375 a 48 kHz. Comprueba las 512 muestras, el bloque siguiente y la segunda instancia. Usa el planificador nativo de la unidad de prueba; el catálogo de edición compartido publica ediciones inmediatas.

El host AUv3 sin conexión puede ofrecer un bloque de renderizado y autorizar la automatización en la dirección de ganancia verificada. Valida la propuesta antes y después de confirmar. Un bloque obsoleto, una dirección denegada, un punto fuera de rango o un permiso revocado impiden renderizar. Una solicitud válida consume la oferta y devuelve PCM.

El cliente Node.js lee el catálogo AUv3 autorizado y el bloque emitido por el host, y usa el SDK de TypeScript para codificar y validar la propuesta programada. El host Python la compara con la propuesta del SDK de Python y usa la solicitud de Node.js para el renderizado nativo de un solo uso.

La prueba AUv3 de dos puntos lee los ticks de origen 8 y 16 del OSTFP. Redondea 187,5 a la muestra par 188 y conserva la muestra exacta 375. La ganancia esperada pasa del 75 % al 25 % y luego al 50 %. La oferta rechaza puntos duplicados, invertidos o excesivos, y la prueba nativa valida toda la lista antes de programarla.

El segundo bloque AUv3 consecutivo comienza en el 50 % leído del árbol nativo de parámetros. La prueba rechaza el 75 % anterior y sitúa los puntos siguientes de OSTFP en las muestras absolutas 516 y 1008, con ganancias del 87,5 % y del 12,5 %. Comprueba ambos bloques completos y la otra instancia.

La prueba AUv3 de límite cambia el tempo en el tick de origen 512. Comprueba la muestra absoluta 511 al final del primer bloque y la 512 al inicio del segundo. Otra entrada con los ticks 512 y 513 produce dos puntos en la muestra 512 al redondear al par más cercano y se rechaza antes de programar.

La prueba de rampa nativa AUv3 empieza en la muestra 508 y llega al 25 % en la 516. El primer bloque termina al 56,25 % y el siguiente empieza al 50 %. La prueba conserva el estado de la rampa entre llamadas y comprueba la otra instancia. Esta prueba nativa se ejecuta por separado de la propuesta de escalón compartida.

La prueba AUv3 lee del OSTFP un carril lineal de ganancia de Production. Con tempo constante usa una sola rampa. Si el tempo cambia en la muestra 512, divide el intervalo allí y usa dos rampas para seguir la curva original en ticks de origen. Los extremos en muestras fraccionarias se rechazan antes de programar.

Otra prueba con cambio de tempo inicia las dos rampas dentro del mismo bloque, en las muestras absolutas 506 y 510. La última termina en la muestra 512. La prueba nativa valida todo el lote antes de programarlo y rechaza inicios fuera del bloque o rampas superpuestas.

El ejemplo AUv3 ofrece rampas lineales de ganancia por separado de los saltos. El host autoriza el parámetro para un bloque fuera de línea, comprueba el inicio, la duración y el valor de llegada, y renderiza tras la confirmación. El ejemplo compara las rampas continuas y las divididas por un cambio de tempo con la curva guardada en el OSTFP.

Una conexión habilitada por el host puede llamar a read-timed-offer por el canal local o a ostf_read_timed_offer por MCP. Por ejemplo, un cliente autorizado puede descubrir que la ganancia principal admite dos puntos de rampa lineal en un bloque de 512 cuadros a 48000 Hz. El host devuelve una oferta nula al caducar el bloque. Las comprobaciones están en test_timed_offer.py. La prueba MCP de AUv3 hace la misma consulta desde otro proceso.

Use preview-timed-render para comprobar la rampa y render-timed para solicitar el PCM fuera de línea. En MCP se llaman ostf_preview_timed_render y ostf_render_timed. Ambas llamadas usan la conexión que leyó la oferta. El host confirma el renderizado y despacha la oferta una sola vez. La prueba AUv3 compara los 512 muestreos y verifica el rechazo de otra instancia y de las peticiones repetidas.

Las pruebas de ganancia VST3 y CLAP para Windows usan el mismo protocolo local para los saltos. Ejecute check_native_automation.py para cada formato y compruebe los cambios en los cuadros 1 y 3, el valor mantenido del 25 por ciento y el rechazo de otra conexión o un reenvío.

Ejecute check_timed_step_mcp.py con las pruebas VST3 y CLAP para reproducir saltos desde un cliente MCP separado. Comprueba el descubrimiento, la vista previa, la negativa del host, un render confirmado y el rechazo de la repetición. VST3 devuelve cuatro muestras mono y CLAP devuelve cuatro cuadros por canal estéreo.

Consulte audioFormat antes de leer el PCM. En el ejemplo CLAP estéreo, planar sitúa las cuatro muestras del canal 0 antes de las del canal 1. En interleaved, cada cuadro contiene una muestra de cada canal en orden. El host rechaza cantidades incorrectas o muestras no finitas.

Para los métodos temporizados, el descriptor del canal local y la lista de herramientas MCP exponen el mismo outputSchema. El cliente puede validar la estructura de la oferta y del PCM antes de leer las muestras. La prueba MCP con VST3 y CLAP coteja los esquemas publicados con las respuestas reales.

Cuando el PCM supera el límite de una respuesta, el render devuelve audioArtifact. El cliente lee rangos con read-timed-audio u ostf_read_timed_audio y comprueba el SHA-256 tras unir los fragmentos. El orden de las muestras figura en audioFormat. Ejecute check_timed_audio_mcp.py para verificar un segundo de PCM estéreo desde otro proceso.

Si se pierde la respuesta de un render completado, llame a read-timed-audio-result u ostf_read_timed_audio_result por la misma conexión con los identificadores originales de instancia y bloque. La prueba MCP cancela la respuesta original, recupera el descriptor y comprueba todos los bytes sin renderizar de nuevo.

Pase la sonda del árbol de parámetros AUv3 a check_timed_audio_mcp.py para probar un render mono de 49152 cuadros. La escucha abarca 96 bloques nativos y cambia la ganancia cerca del principio y del final. El cliente compara todos los bytes PCM recuperados y el host verifica que la otra instancia conserve su ganancia inicial.

Use check_timed_audio_mcp.py --portable-dsp con una biblioteca C ABI de Portable DSP instalada. Aplica ganancia fija a tres tramos estéreo y verifica los 768000 bytes tras cancelar la respuesta MCP original. Se usa la C ABI de la biblioteca autónoma.

Use check_timed_audio_mcp.py --portable-ramp con el ejecutable autónomo portable_dsp_gain_timeline. La prueba comprueba dos rampas consecutivas en un límite de bloque DSP y recupera los 768000 bytes PCM tras cancelar la respuesta MCP.

Añada --dsp-block-frames 511 a la prueba de rampas Portable DSP para cambiar el tamaño de procesamiento. El PCM recuperado coincide con el caso de 512 cuadros. El ejemplo autónomo también compara el audio completo con bloques de 1, 257, 1024 y 48000 cuadros.

<a id="clap-value-rescan"></a>
<a id="read-a-clap-value-notification"></a>
### Leer un aviso de valor de CLAP

Compila el host de pruebas CLAP y el módulo de ganancia. Al recuperar un estado válido, el módulo emite una llamada nativa `CLAP_PARAM_RESCAN_VALUES`. La referencia lee el valor nuevo y mantiene las revisiones del catálogo y del proyecto. La propuesta previsualizada antes de recuperar el estado devuelve `stale` porque cambió el valor actual esperado. Undo de una edición nueva restaura byte por byte el estado recuperado. Una recuperación fallida no emite avisos.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-value-rescan $ClapHost $ClapGain
```

<a id="clap-metadata-rescan"></a>
<a id="read-a-clap-metadata-notification"></a>
### Leer un aviso de metadatos de CLAP

Compila `portable_dsp_metadata_clap_fixture` y usa la ruta de su módulo. La primera recuperación válida cambia `Gain` por `Recalled gain` y envía un aviso combinado de información y valor. La referencia relee el nombre y avanza solo la revisión del catálogo. La propuesta anterior se rechaza aunque la ganancia coincida. La segunda recuperación solo avisa del valor. Apply y Undo de una propuesta nueva restauran los bytes originales.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-metadata-rescan $ClapHost $MetadataFixture
```

<a id="vst3-metadata-rescan"></a>
<a id="read-a-vst3-title-notification"></a>
### Leer un aviso de cambio de nombre de VST3

Compila el módulo de prueba para Windows con `-DOSTF_VST3_METADATA_FIXTURE`. En la primera recuperación válida, el controlador llama a `IComponentHandler::restartComponent(kParamTitlesChanged)`. La referencia relee el nombre `Recalled gain`, avanza solo la revisión del catálogo y rechaza la propuesta obsoleta. Apply y Undo de una propuesta nueva restauran exactamente los bytes del estado.

```powershell
clang++ -std=c++17 -static -shared -DOSTF_VST3_METADATA_FIXTURE -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/vst3-metadata.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/vst3-metadata-probe.exe
python examples/sdk/tools-editing/check_native_parameter.py --vst3-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3
```

<a id="multi-metadata-rescan"></a>
<a id="verify-device-scoped-catalog-updates"></a>
### Verificar las actualizaciones del catálogo por dispositivo

Abre los dos módulos de prueba de metadatos en un proyecto de referencia. El aviso de cambio de nombre modifica solo el catálogo del dispositivo emisor. La propuesta previsualizada del otro dispositivo sigue siendo aplicable. Al confirmarla avanza la revisión compartida del proyecto y quedan obsoletas las propuestas preparadas contra la revisión anterior.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --multi-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3 $ClapHost $MetadataFixture
```

La primera llamada a `PluginSessionAttachment.poll_catalog_changes()` devuelve los catálogos que se pueden leer. Las siguientes devuelven los catálogos cuyos parámetros, valores o permisos legibles cambiaron y los ID de los catálogos que dejaron de estar disponibles. El cambio exclusivo en la revisión del proyecto no produce una actualización de catálogo. Sustituir la suscripción o desconectar cierra las consultas anteriores. Una conexión nueva empieza con los catálogos que puede leer en ese momento.

Si falla una lectura del dispositivo, la consulta devuelve `unavailable` y conserva el último resultado correcto como base de comparación. No devuelve catálogos parciales. Al reintentar puede entregar el cambio pendiente. Si la suscripción termina durante la lectura, devuelve `closed` y la conexión nueva parte de los catálogos que puede leer.

<a id="restore-state-in-fresh-instances"></a>
### Restaurar el estado en instancias nuevas

Con `--clap`, el comando captura ambos estados nativos después de Apply y guarda un OSTFP. Cada dispositivo de Production apunta a un recurso `pluginState` mediante `stateAssetId`. El Manifest vincula el recurso con su miembro del ZIP y registra el resumen y el tamaño. El Core se copia byte por byte del ejemplo publicado.

```mermaid
flowchart LR
  Apply["Apply 25%"] --> Save["Capture native bytes"]
  Save --> File["OSTFP · Production → Manifest → state member"]
  File --> Open["Reopen in both SDKs → check loaded plug-in ID"]
  Open --> Check["Compare gain, samples and recaptured bytes"]
```

JavaScript y Python vuelven a abrir el paquete y verifican los bytes de cada dispositivo. El host de referencia comprueba el ID del complemento cargado y restaura el 25 % en una instancia nueva solo con los bytes recuperados. Rechaza los vínculos invertidos o ausentes y los resúmenes incorrectos antes de restaurar. Un estado dañado o de otro formato conserva la ganancia restaurada. Omitir `--clap` verifica el 25,5 % solo en VST3 con un archivo de estado aparte. La recuperación en un DAW independiente sigue pendiente.

<a id="replace-one-saved-device-state"></a>
### Sustituir el estado guardado de un dispositivo

La regresión SDK instalada cubre VST3, CLAP y archivo AU escribe con bytes de fijación opaca. Comproba los reemplazos de longitud diferente, los ZIPs no-op exactos, la preservación de miembros y vinculantes, las solicitudes fijas y desajustadas, los dispositivos perdidos y la negativa de un estado compartido. La repetición de hosts a continuación ejerce la aplicación nativa por separado. [Regresión de archivos instalada](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.py)

La misma reproducción captura un segundo estado VST3 al 62,5 %. Cada SDK prepara la sustitución verificando la identidad del ZIP original y el ID exacto del complemento guardado. Ambos SDK producen los mismos bytes del ZIP. En instancias nuevas, VST3 recupera el 62,5 % y CLAP mantiene el 25 %. El Score, el WAV ajeno al cambio y el miembro de estado de CLAP conservan sus bytes.

Se rechaza una identidad de ZIP antigua o un ID de complemento distinto. Si el estado coincide, se devuelve el ZIP exacto. Un estado de otra longitud se trata como datos opacos y se actualizan sus declaraciones. El host confirma el candidato y gestiona Undo. [Contrato de la API](../../../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state)

<a id="save-and-undo-with-a-competing-writer"></a>
### Guardar y deshacer con un escritor competidor

La misma reproducción usa SQLite en los modos de diario de reversión y WAL. Antes de guardar, el host de referencia conserva el ZIP original y la identidad del ZIP propuesto. El guardado y el recibo se registran en una sola transacción. Un proceso nuevo consulta ese recibo para decidir si puede ejecutar el Undo preparado.

```mermaid
flowchart LR
  Base["1 · Original"] --> Apply["2 · Save VST3 edit"]
  Apply --> Undo["3 · Restore original ZIP"]
  Undo --> Other["4 · Independent CLAP save wins"]
  Other --> Rebase["5 · Fresh VST3 save"]
  Rebase --> Latest["6 · Later CLAP save"]
  Latest --> Reject["Older Undo leaves revision 6 intact"]
```

Reintentar Undo devuelve su recibo original sin avanzar la revisión. Una edición preparada que perdió el guardado concurrente no puede deshacerse. Al abrir la revisión 3 se restauran ambas ganancias al 25 %. En la revisión 6 se recupera VST3 al 62,5 % y CLAP al 25 %. Los dos modos de diario producen los mismos bytes de ZIP para esas revisiones.

<a id="refresh-authorized-plug-in-views-in-another-tool"></a>
### Actualizar las vistas autorizadas del complemento en otro Tool

Los dos hosts de Project Sync reproducen los mismos ocho puntos verificados de SQLite. El editor mantiene CLAP seleccionado y lee en su vista autorizada en segundo plano el cambio de ganancia de VST3 del 25 % al 62,5 % y el retorno al 25 % con Undo. Otro Tool recibe únicamente la vista de VST3. Los valores de ganancia se relacionan con las identidades del estado nativo observado.

```mermaid
flowchart LR
  Commit["Committed change / Undo"] --> Notice["Notice · subscription and revision"]
  Notice --> Editor["Editor · CLAP selected, VST3 view refreshed"]
  Notice --> Watcher["Watcher · authorized VST3 view"]
  Revoke["Narrow editor grant"] --> Score["New subscription · score title only"]
```

El aviso contiene el ID de suscripción y la revisión. Los Tools leen las vistas autorizadas al recibirlo. Una escritura rechazada no emite avisos. Tras limitar el editor al título del Score, la suscripción retirada ya no puede leer ni consultar avisos. Sus respuestas tardías y avisos duplicados no reemplazan la vista actual. La reproducción se ejecuta en el proceso de referencia con estados nativos guardados y conserva el mismo formato de persistencia.

<a id="replay-the-parameter-views-through-vst3"></a>
### Reproducir las vistas de parámetros mediante VST3

Compila la sonda de Project Sync para Windows y el módulo VST3 con `OSTF_TOOLS_PROFILE_FIXTURE` siguiendo los [pasos de compilación nativa](#verify-the-native-project-sync-binding). Asigna sus rutas a `$SyncProbe` y `$SyncFixture`.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain --vst3-sync $SyncProbe $SyncFixture
```

El verificador exporta ocho pares de vistas por SDK. El host nativo los reproduce con dos instancias de prueba del Tool VST3. Comprueba los bytes devueltos, una respuesta de revisión obsoleta y un aviso pendiente de antes de reducir el alcance. Los avisos duplicados y los guardados rechazados no añaden lecturas. Sigue pendiente la prueba en un DAW independiente.

<a id="read-a-typed-parameter-catalog"></a>
### Leer el catálogo de parámetros tipados

Leer un parámetro autorizado por host Revisión del catálogo 1 (hasta 65,536 UTF-8 bytes) para mostrar un control. Utilice el parámetro ID para la selección. Los nombres y las etiquetas de elección pueden repetirse. Mostrar el valor actual sólo con acceso de lectura. La escritura, la automatización y la modulación son donaciones independientes.

El SDK valida la estructura y los dominios. Revise la instancia devuelta y el producto contra el descubrimiento y el proyecto y la revisión contra la solicitud actual antes de mostrar los valores. Respuesta a la tubería denegada (en inglés)`null`) difiere de una lista válida de parámetro vacío. Se debe descartar una respuesta desajustada. Releer antes de proponer una edición. SDK 1.x conserva las firmas y diagnósticos existentes. No se necesita migración.

- japonés — Verifique el ID de instancia y el producto incluso cuando varias instancias comparten un producto. Ocultar valores sin permiso de lectura.
- Español — Paso la instancia y el producto aunque haya varias copias. Oculte el valor sin permiso de lectura.
- 简体中文 — Ejemplos de la misma mercancía del mismo tipo de mercancías, el grupo de pandillas nucleus ejemplo ID Productos varios.

Después de la construcción TipoScript, ejecutar `python tools/check_selected_velocity.py --operation catalog`. Los 122 casos de Windows x64 emparejados cubren tres tipos, las 16 combinaciones de acceso, desajustes de identidad y el límite UTF-8. El diagrama de abajo todavía describe los adaptadores numéricos. La cobertura booleana y la elección viene de los accesorios.

La reproducción lee el catálogo de ganancia con JavaScript y Python antes y después de Apply y tras Undo. Los adaptadores presentan porcentajes al cliente a partir del intervalo normalizado de VST3 y la relación de ganancia lineal de CLAP.

```mermaid
flowchart LR
  VST["VST3 · normalized"] --> Catalog["Authorized gain · percent"]
  CLAP["CLAP · ratio"] --> Catalog
  Catalog --> Tool["Tool · domain, permission and current value"]
```

Ambos analizadores validan también las filas booleanas y de opciones con casos compartidos. La reproducción nativa prueba cambios numéricos inmediatos y no anuncia permisos de automatización ni modulación. [Contrato del catálogo](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [SDK API](../../../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

<a id="check-a-live-vst3-auxiliary-input"></a>
## Comprobar una entrada auxiliar de VST3

El cargador de Windows consulta los buses de VST3 después de restaurar el estado guardado en una instancia nueva. El módulo presenta una entrada principal mono en el índice 0 y una auxiliar mono en el índice 1. El adaptador usa el ID de clase, el rol de bus, el índice y el número de canales observado. Ambos buses muestran el mismo nombre. La asignación a `vst3-input.1` pertenece a este adaptador de referencia.

Ambos SDK validan la conexión guardada del detector mono, señalan una discrepancia para una fuente estéreo y rechazan la entrada principal como destino. Un bloque nativo independiente compara cuatro muestras con la señal auxiliar aplicada. El módulo original también ejecuta su prueba habitual de parámetros mono.

Para compilar los módulos VST3 de Windows, siga las [C++ construye instrucciones](../../../sdk/cpp/README.md#windows-native-module-smoke-test), compile el SDK de TypeScript y ejecute la comparación con los tres archivos compilados.

```console
cmake --build BUILD_DIR --config Release --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture ostf_vst3_gain_fixture
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_PROBE VST3_SIDECHAIN_MODULE VST3_GAIN_MODULE
```

<a id="check-an-au-auxiliary-input"></a>
## Comprobar una entrada auxiliar de AU

La variante de referencia AUv3 declara dos buses de entrada y lee sus índices y canales activos tras restaurar el estado guardado. En este módulo de prueba, el anfitrión usa la entrada 0 para el audio principal y asigna la entrada 1 al puerto de detector guardado. El adaptador proporciona esta asignación al SDK. [Matriz de buses de entrada de Apple](https://developer.apple.com/documentation/audiotoolbox/auaudiounitbusarray?language=objc)

La comparación de macOS comprueba la entrada del detector mono y rechaza una fuente estéreo o el ID de la entrada principal. Cuando la conexión coincide, el anfitrión sigue las vinculaciones de recursos guardadas y lee cuatro muestras de cada WAV de programa y detector. Las dos regiones empiezan en fotogramas distintos y tienen muestras adicionales fuera del recorte. El anfitrión envía al AU solo las muestras seleccionadas y compara cuatro muestras de salida. Antes de ejecutar la comparación, compile la sonda y el SDK de TypeScript.

```console
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o au-probe
npm --prefix sdk/typescript run build
python3 examples/sdk/tools-editing/check_au_sidechain_binding.py ./au-probe
```

Añadir `--evidence-directory AU_EVIDENCE` para guardar el OSTFP abierto, el PCM mono Float32 y la observación de ruta. El verificador sin conexión vuelve a abrir el proyecto, comprueba el estado guardado y la conexión del detector y compara los hashes de ambos recortes de entrada y del audio capturado. La comprobación cubre el ejemplo de referencia. La observación indica el puerto que usó el anfitrión.

```console
python3 examples/sdk/tools-editing/check_au_sidechain_evidence.py AU_EVIDENCE
```

Para comprobar un anfitrión separado, ejecute los siguientes comandos con el ejemplo exportado. El adaptador recibe `reopen`, la ruta del OSTFP de entrada, las rutas de salida del PCM y de la observación, y los ID guardados del canal y del dispositivo. Abre el OSTFP en modo de solo lectura y escribe los dos archivos de salida. El verificador guarda el recibo del anfitrión y puede revisarlo después a partir de los archivos.

```console
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --host-name "AU reference host" --host-build BUILD_ID --host-adapter python3 examples/sdk/tools-editing/au_sidechain_reference_adapter.py ./au-probe
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --verify
```

El mismo comando admite un adaptador de DAW. El adaptador entrega la observación de entrada y el PCM capturado en ese DAW. El recibo registra la coincidencia con este ejemplo.

La comparación de ganancia guardada prepara la misma edición en TypeScript y Python. Una reducción de unos 6.02 dB divide por dos la amplitud de la señal del detector. La prueba compara los miembros ZIP y vuelve a abrir el archivo editado y el original en instancias nuevas de AU. Se conservan exactamente los bytes del estado del plug-in y de ambos recortes WAV.

```console
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py ./au-probe AU_EVIDENCE AU_GAIN_EDIT
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py AU_EVIDENCE AU_GAIN_EDIT --verify
```

El comando sin conexión compara los archivos de TypeScript y Python, los cambios exactos de Production y Manifest, y las dos capturas PCM con sus orígenes. Usa la evidencia de referencia original y el directorio de la edición guardada.

<a id="check-typed-proposals-before-dispatch"></a>
## Validar las propuestas tipadas antes de enviarlas al complemento

Compila el SDK de JavaScript y prepara la importación del SDK de Python instalándolo localmente o configurando `PYTHONPATH` con la ruta absoluta de `sdk/python/src`. Desde la raíz ejecuta `python examples/sdk/tools-editing/test_typed_parameter_gate.py`. Las dos referencias comprueban 23 propuestas inmediatas y 26 de automatización por bloque. Las pruebas cubren números, booleanos, opciones, instancias equivocadas, permisos revocados o ausentes, revisiones antiguas, unidades erróneas y valores actuales desactualizados.

Si el anfitrión construye la solicitud directamente, la revisión debe ser el número 1. Ambos SDK devuelven `invalid-proposal` si es un booleano.

```mermaid
flowchart LR
  Tool["Tool proposal"] --> Gate["Host · check IDs, grants, revisions and values"]
  Catalog["Current authorized catalog"] --> Gate
  Gate --> Checked["checked · wait for confirmation"]
  Gate --> Rejected["Rejected · skip dispatch"]
```

La prueba compartida compara las decisiones antes del envío al complemento. La [reproducción de VST3 y CLAP en Windows](#compare-the-live-vst3-and-clap-gain-controls) pasa la misma solicitud de ambos SDK a `ReferenceParameterHost.typed_proposal`. El host construye el catálogo autorizado a partir del estado nativo, comprueba el valor actual antes de escribir y comparte la ruta de Undo. Rechaza ID no publicados, unidades incorrectas, permisos revocados y solicitudes antiguas. Ambas ganancias pasan del 37,5 % al 25 %. Después, CLAP rechaza al aplicar el 25,5 % porque Float32 no puede representarlo exactamente. Conserva la ganancia, las revisiones y los bytes de estado del cambio anterior. Undo devuelve la ganancia al 37,5 %. [Borrador de la propuesta](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference)

El host admite un `request_id` opcional con los bytes de una propuesta confirmada. Procesa las lecturas del catálogo, Apply y Undo de forma secuencial. La prueba pausa la primera escritura y envía dos peticiones: la repetición idéntica recupera el resultado original y la propuesta distinta produce un conflicto. Si se pierde la respuesta, repetir ID y bytes recupera el resultado y la revisión iniciales sin escribir otra vez, incluso después de Undo. Si los bytes difieren, devuelve `request-id-conflict`. Al revocar el permiso, devuelve `denied` antes de exponer el recibo. Conserva los éxitos en memoria durante la sesión.

El host puede emitir un `caller_scope` para cada cliente. El cliente aporta su ID de solicitud y el host de confianza pasa el identificador de ámbito local y aplica los permisos comunes a ambas partes. El mismo ID funciona en ámbitos independientes. Revocar uno bloquea su catálogo y recibos y deja activo el otro. El ámbito predeterminado sirve para llamadas locales del host.

`ParameterAttachment` vincula el ámbito a una suscripción de Project Sync existente. La desconexión cierra las dos rutas. Sustituir la suscripción por una vista de solo Score o cerrar el proyecto invalida la ruta de parámetros anterior. Al reconectar, se abre un ámbito nuevo con sus propios recibos. El ejemplo cubre la vigencia del acceso. Las revisiones y las vistas guardadas de Project Sync se prueban por separado.

<a id="saved-typed-parameter"></a>
<a id="save-a-typed-parameter-edit-and-publish-the-committed-view"></a>
## Guardar un cambio de parámetro tipado y publicar la vista confirmada

Ejecuta el [verificador de cambios guardados](../../../../../../examples/sdk/tools-editing/check_saved_typed_parameter.py) con los módulos de prueba de ganancia VST3 y CLAP para Windows. El host de referencia mantiene un dispositivo activo y un punto de guardado OSTFP que se actualiza tras comprobar su revisión. Lee y prepara el estado nativo, prepara Undo, guarda el ZIP y publica la revisión correspondiente de Project Sync. El observador consulta la nueva ganancia en los registros del estado guardado. El otro dispositivo conserva el 25%. Undo restaura los bytes originales del ZIP. Una vista previa, una unidad incorrecta, una solicitud obsoleta y la consulta de un resultado ya registrado dejan la revisión intacta.

```mermaid
flowchart LR
    Apply["Typed Apply or Undo"] --> Native["Live gain and native state"]
    Native --> Save["Commit OSTFP checkpoint"]
    Save --> Notice["Project Sync notice"]
    Notice --> Watcher["Second client reads the saved gain"]
```

Ejecuta el comando desde la raíz del repositorio. Usa el cargador y el módulo VST3 de prueba de las [instrucciones para Windows](../../../sdk/cpp/README.md#windows-native-module-smoke-test) como `$VstHost` y `$VstGain`. El verificador inicia el cargador con `--fixture --parameter-session`. Asigna a `$ClapHost` y `$ClapGain` el host de pruebas y el módulo CLAP de ganancia compilados antes.

```powershell
python examples/sdk/tools-editing/check_saved_typed_parameter.py $VstHost $VstGain $ClapHost $ClapGain
```

El verificador también confirma cambios competidores en ambos dispositivos desde otro proceso SQLite mientras se prepara el guardado del cambio tipado. La edición que pierde devuelve al dispositivo la ganancia y los bytes de estado anteriores, conserva el punto de guardado que ganó y no crea recibo de Apply, entrada de Undo ni aviso. El observador sigue leyendo la última revisión publicada hasta que el host incorpora el guardado competidor.

Al recargar el punto de guardado ganador, el dispositivo activo vuelve al 37,5 % guardado y se publica una sola vez la revisión 4. El otro dispositivo conserva el 50 %. Una propuesta nueva puede aplicarse en la revisión 5. Undo publica la revisión 6 y restaura el ZIP ganador byte por byte. El host de referencia puede recargar la revisión inmediatamente posterior. Si se perdió varias, solicita volver a abrir el proyecto.

El verificador interrumpe un guardado antes de confirmarlo y descarta la respuesta de otro después de la confirmación. En el primer caso restaura el estado del dispositivo sin aviso ni Undo. En el segundo, el host recupera el recibo mediante la revisión base, la identidad del ZIP y el ID exacto de la operación. Devuelve la revisión confirmada y publica una vista sin volver a escribir en SQLite ni en el dispositivo.

Si se pierde la respuesta de guardado de Undo, se consulta el recibo de la misma forma. Otro proceso puede recuperar la revisión de Undo y el recibo original de Apply sigue disponible. El ZIP restaurado se publica una sola vez.

Si otro proceso guarda un punto más reciente antes de recuperar la respuesta perdida, el recibo anterior queda en el historial. El host conserva el ZIP nuevo y restaura el estado anterior del dispositivo sin publicar la revisión superada. Para volver a editar, pide abrir de nuevo el proyecto.

El verificador abre el último punto SQLite en un proceso nuevo del complemento e inicia otra instancia de Project Sync. La revisión de vista comienza en 1 y el guardado conserva la revisión 8 de SQLite como base. Se rechazan las solicitudes de la instancia anterior. Apply y Undo publican las revisiones de vista 2 y 3 y guardan las revisiones 9 y 10 de SQLite. Undo restaura exactamente el ZIP que se volvió a abrir.

El verificador exporta los ZIP guardados en SQLite y reproduce la secuencia con Project Sync en JavaScript. La sesión de Python con el dispositivo activo y la reproducción de JavaScript coinciden en la identidad de los ZIP, la ganancia visible, las revisiones y los avisos durante Apply, Undo, fallos, guardados superados y el inicio de otra sesión.

Usa `--vst3-sync $SyncProbe $SyncFixture` para reproducir los bytes exactos de ambas implementaciones con dos Tools VST3 activos. El verificador nativo comprueba las 17 etapas. Al volver a abrir sustituye ambas suscripciones y rechaza avisos tardíos de la suscripción anterior y respuestas por debajo de la revisión solicitada. Las ediciones rechazadas y los avisos repetidos no causan lecturas adicionales. [Compilación del verificador](#replay-the-parameter-views-through-vst3)

<a id="save-both-devices-in-one-ostfp"></a>
<a id="save-both-devices-in-one-ostfp-checkpoint"></a>
### Guardar ambos dispositivos en un mismo punto de guardado OSTFP

El comando anterior abre VST3 y CLAP en un proyecto guardado. Guardar VST3 al 50 % mantiene CLAP al 25 %. Guardar después CLAP al 37,5 % conserva el estado VST3 previo. Undo del último cambio CLAP restaura el ZIP anterior byte por byte. El Score y el WAV conservan sus bytes, y ambos SDK resuelven los mismos vínculos de estado. Al volver a abrir, la revisión de sincronización empieza en 1 y el siguiente guardado continúa la numeración de SQLite.

```mermaid
flowchart LR
    A["Open · VST3 25% / CLAP 25%"] --> B["Save VST3 · 50% / 25%"]
    B --> C["Save CLAP · 50% / 37.5%"]
    C --> D["Undo CLAP · restore preceding ZIP"]
    D --> E["Reopen · VST3 50% / CLAP 25%"]
```

El verificador también inserta dos instancias del mismo producto VST3 en una pista. Usa el canal y el ID de dispositivo para identificar cada instancia. Undo de la segunda edición restaura exactamente el ZIP anterior y conserva el valor guardado de la primera. Ambos SDK resuelven los vínculos por separado. Si dos instancias activas apuntan al mismo vínculo guardado, el host las rechaza antes de modificar ninguna.

<a id="reload-an-external-multi-device-save"></a>
### Recargar un guardado externo con varios dispositivos

El verificador guarda un OSTFP sucesor desde otro proceso Node. Durante la recarga fuerza al segundo dispositivo a rechazar su estado después de restaurar el primero. El host revierte ambos y mantiene la vista anterior de Project Sync. Al reintentar con éxito, restaura ambos y publica una sola revisión. Una edición nueva seguida de Undo restaura exactamente el ZIP guardado por el otro proceso.

El verificador también hace que otro proceso Node confirme un ZIP más reciente entre las dos restauraciones. El host descarta la recarga superada, recupera el estado previo de ambos dispositivos y mantiene la vista de sincronización anterior. Como la sesión perdió dos revisiones de guardado, se vuelve a abrir el ZIP más reciente con otra identidad de Project Sync. Una nueva edición parte de esa revisión y Undo restaura el ZIP ganador byte por byte.

Si un dispositivo también rechaza la reversión, el host termina la sesión actual. Los identificadores de acceso existentes pierden el descubrimiento, el catálogo, las propuestas, la consulta de recibos y Undo, tengan o no suscripción a Project Sync. El ZIP guardado se conserva. Al volver a abrir, el host restaura ambos dispositivos con una identidad nueva y permite reanudar la edición.

El anfitrión común de referencia en Python aplica y deshace cambios de booleanos y opciones. El adaptador nativo convierte los valores. El cliente envía un booleano JSON o el ID de la opción del catálogo, sin unidad. En Windows las pruebas VST3 y CLAP ejercitan ambos tipos por el canal JSON, con relectura, reintentos de recibos y reversión.

La referencia AUv3 puede probar los mismos dos tipos discretos asignando valores de ganancia conocidos en su adaptador. Ejecuta el comprobador del árbol de parámetros AU con `--discrete` y la sonda compilada. La secuencia mide las dos instancias, comprueba la reversión y restaura el estado editado en una instancia nueva.

La prueba de guardado reproduce cambios de booleanos y opciones con dos instancias del mismo producto. El anfitrión guarda el estado editado en OSTFP, publica los valores tipados mediante Project Sync y reabre ambos dispositivos en instancias nuevas. Deshacer restaura los bytes del OSTFP original. Los bytes del otro dispositivo, la partitura y el WAV fuente se conservan durante la edición.

La prueba de guardado también confirma un cambio en el otro dispositivo desde un segundo anfitrión mientras el primero espera confirmación. La primera propuesta caduca sin dejar recibo ni escritura nativa. Tras la conciliación explícita, el OSTFP guardado y la vista tipada de Project Sync coinciden. Una reversión con una revisión antigua conserva el archivo que ganó el guardado.

La referencia también comprueba un conflicto después de escribir un valor tipado en el plug-in. Si otro anfitrión guarda primero, el anfitrión original restaura el estado exacto del plug-in y conserva la vista actual de Project Sync. La edición rechazada carece de recibo y no se puede deshacer. Una conciliación explícita carga el estado guardado.

La referencia simula que el adaptador del plug-in informa de un fallo tras cargar el estado guardado. El anfitrión restaura el estado activo anterior y conserva la revisión publicada. Un reintento correcto carga el estado guardado y publica una sola revisión nueva.

Si un segundo guardado adelanta al punto de control tipado durante la restauración nativa, el anfitrión de referencia restaura el estado activo anterior y conserva la revisión actual de Project Sync. Al reabrir, carga el archivo guardado más reciente y publica los valores tipados restaurados en una nueva sesión.

Si fallan tanto la restauración nativa como su reversión, la referencia cierra la sesión del proyecto afectado. Los clientes de catálogo y edición pierden el acceso, y las suscripciones de Project Sync existentes dejan de leerla. Una nueva sesión puede cargar el último OSTFP confirmado.

Tras cerrar la sesión, un cliente ya conectado por tubería JSON recibe una lista de instancias vacía, un catálogo nulo y denegaciones para vista previa, aplicación, consulta de recibos y reversión. Las respuestas usan los esquemas de salida publicados.

Una aplicación o reversión cuyo guardado falla puede dejar un cambio provisional en el plug-in nativo. Si no se puede revertir, el anfitrión de referencia devuelve reopen-required, cierra el acceso de clientes y Project Sync y permite que una sesión nueva cargue el último OSTFP confirmado.

Revocar el permiso de escritura de un cliente tras preparar el cambio nativo también puede requerir una reversión. Si falla, se cierra la sesión y se devuelve reopen-required.

Para VST3 o CLAP, ejecuta `check_saved_discrete_parameter.py` con el formato, el modo (`switch` o `choice`), la sonda y el módulo. Para AUv3, ejecuta `check_au_parameter_tree.py --saved-discrete` con la sonda AU compilada.

<a id="apply-and-undo-a-boolean-clap-switch"></a>
## Aplicar y deshacer un interruptor booleano de CLAP

Compila el ejemplo CLAP de Portable DSP con `BUILD_TESTING=ON`. Ejecuta `python examples/sdk/tools-editing/check_native_switch.py CLAP_HOST SWITCH_MODULE` con el ejecutable `portable_dsp_clap_test` y el módulo `portable_dsp_switch_clap_fixture.clap`. El interruptor de prueba tiene un ID de CLAP y una cabecera de estado propios. Declara un parámetro por pasos con valores nativos 0 y 1. El catálogo lo presenta a la herramienta como un valor booleano de JSON.

```mermaid
flowchart LR
  A["true · pass stereo audio"] -->|Confirm false| B["false · silence"]
  B -->|Undo| C["true · original samples and state bytes"]
  B -->|Save and reopen| D["fresh instance · silence"]
```

Ambos SDK comprueban la misma propuesta. El host aplica el cambio tras la confirmación. Se rechazan el cero numérico en la propuesta booleana, un permiso de escritura revocado y una propuesta obsoleta. La prueba nativa comprueba cuatro muestras por canal en cada paso.

Para repetir la propuesta con VST3, compila el [módulo de prueba para Windows](../../../sdk/cpp/README.md#windows-native-module-smoke-test) con `-DOSTF_VST3_SWITCH_FIXTURE` y un nombre de salida distinto. Compila el cargador con las opciones habituales. Ejecuta `python examples/sdk/tools-editing/check_native_switch.py --vst3 VST3_HOST SWITCH_MODULE`. El interruptor VST3 tiene un ID de clase propio, `stepCount: 1` y una cabecera de estado distinta. El cargador comprueba cuatro muestras mono.

<a id="apply-and-undo-a-clap-choice"></a>
## Aplicar y deshacer una opción de CLAP

Compila los ejemplos CLAP de Portable DSP con `BUILD_TESTING=ON`. Ejecuta `python examples/sdk/tools-editing/check_native_switch.py --clap-choice CLAP_HOST CHOICE_MODULE` con `portable_dsp_clap_test` y `portable_dsp_choice_clap_fixture.clap`.

| ID de propuesta | Texto visible | Valor nativo de CLAP | Ganancia |
|---|---|---:|---:|
| `double-level` | Double | 2 | 200% |
| `muted-level` | Muted | 0 | 0% |
| `unity-level` | Unity | 1 | 100% |

El adaptador identifica las opciones por su ID con independencia del orden de presentación. Ambos SDK rechazan como valores de propuesta la etiqueta `Double`, un ID desconocido y el número `2`. Al confirmar, se duplica la ganancia. Deshacer restaura las muestras y los bytes de estado originales. La prueba también aplica la opción de silencio y restaura en una instancia nueva el nivel doble guardado.

Para VST3, compila el [módulo de prueba para Windows](../../../sdk/cpp/README.md#windows-native-module-smoke-test) con `-DOSTF_VST3_CHOICE_FIXTURE` y un nombre de salida distinto. Ejecuta `python examples/sdk/tools-editing/check_native_switch.py --vst3-choice VST3_HOST CHOICE_MODULE` con el cargador recompilado. VST3 usa las posiciones normalizadas `0`, `0.5` y `1` con `stepCount: 2`. Los mismos ID de propuesta seleccionan silencio y ganancia unitaria o doble.

<a id="check-a-block-automation-proposal"></a>
## Comprobar una propuesta de automatización por bloque

SDK 1.x comprueba una revisión 1 paso o propuesta de rampa lineal contra un catálogo autorizado y bloque host-issued. Los offsets de marcos deben aumentar estrictamente dentro de `[0, frameCount)`. Las lámparas requieren un parámetro numérico explícitamente habilitado. Las duraciónes son números enteros positivos hasta la longitud del bloque. Una rampa puede terminar en la siguiente cuadra. El anfitrión rastrea los acontecimientos pendientes a través de las solicitudes.

A `checked` el resultado permite un nuevo examen. El host de referencia requiere subvenciones booleanas, confirma por separado y vuelve a comprobar el acceso, bloquear la identidad y el catálogo después de la devolución de la mano. Retorno de una oferta vencida o sustituida `stale-block`. Revoked access returns `denied`. Ni envía audio. Las firmas y decisiones existentes de SDK no cambian.

- japonés — Reconfirme derechos de remisión, permisos de control automático y bloques de destino justo antes del procesamiento del discurso.El host es responsable de gestionar la lámpara a través de la manzana.
- Español — Antes de procesar audio se revisan el bloque y permisos de lectura y automatización. El anfitrión gestiona las rampas entre bloques.
- 简体中文 — Revise los permisos de bloqueo objetivo, lectura y automatización antes del procesamiento. El host gestiona rampas a través de bloques.

Después de la construcción TipoScript, ejecutar `python tools/check_selected_velocity.py --operation block` contra paquetes instalados. Las pruebas emparejadas cubren 900 combinaciones de posiciones de marco, longitudes de bloque y duración de paso o rampa. Los cheques de audio nativos a continuación cubren los pasos fuera de línea.

La prueba compartida `python examples/sdk/tools-editing/test_typed_parameter_gate.py` verifica 26 propuestas en ambos SDK. El bloque de cuatro muestras del host admite desplazamientos de 0 a 3. El ejemplo fija un 25,5 % en 0 y un 50 % en 3. Antes de aceptar los puntos comprueba la revisión del proyecto y del catálogo, el valor actual, el ID de bloque y el permiso explícito de automatización.

| Desplazamiento de muestra | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Ganancia propuesta (%) | 25.5 | 25.5 | 25.5 | 50 |

Las referencias rechazan la muestra 4, desplazamientos repetidos o desordenados, valores fuera del dominio y un ID de bloque caducado. Esta prueba comprueba la validación de la propuesta. [Borrador del contrato](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

La prueba nativa usa la misma validación con el módulo de ganancia CLAP. Ejecuta `python examples/sdk/tools-editing/check_native_automation.py CLAP_HOST GAIN_MODULE` con `portable_dsp_clap_test` y `portable_dsp_gain_clap.clap`. La propuesta confirmada parte del 100 %, fija un 50 % en la muestra 1 y un 25 % en la 3. La prueba comprueba la ganancia inicial, encola dos eventos nativos y devuelve las cuatro muestras de cada canal.

| Muestra | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Salida izquierda | 1 | 0.5 | 0.5 | 0.25 |
| Salida derecha | −1 | −0.5 | −0.5 | −0.25 |

La prueba comprueba que la vista previa, un permiso revocado y un ID de bloque ya consumido no producen renderizados adicionales. También rechaza una ganancia esperada obsoleta.

Para VST3, compila el [módulo de Windows](../../../sdk/cpp/README.md#windows-native-module-smoke-test) con `-DOSTF_VST3_AUTOMATION_FIXTURE` y un nombre distinto. Vuelve a compilar el cargador y ejecuta `python examples/sdk/tools-editing/check_native_automation.py --vst3 VST3_HOST GAIN_MODULE`. El módulo recibe ambos puntos en una cola VST3. La salida mono coincide con el canal izquierdo de CLAP. Se conservan las muestras y la ganancia anteriores si el segundo punto queda fuera de rango.

<a id="render-a-saved-device-automation-lane"></a>
## Renderizar una pista de automatización guardada

Ejecuta `python examples/sdk/tools-editing/check_saved_automation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` con los dos módulos anteriores. La prueba crea un OSTFP con los bytes del estado nativo original y dos pistas escalonadas de Production. Cada pista usa el ID nativo del parámetro. El límite normalizado equivale al 100 % de ganancia en VST3 y al 200 % en CLAP. Los valores normalizados guardados difieren, pero las propuestas de ganancia coinciden.

A 48 kHz y 24 000 PPQ el Score cambia de 120 a 240 BPM en el tick de origen 2. Ambos SDK reabren el paquete, evalúan los puntos guardados y comparan las posiciones exactas y redondeadas. El bloque de cuatro muestras empieza en 0.

| Tick de origen | 0 | 1 | 4 | 6 |
|---|---:|---:|---:|---:|
| Muestra absoluta | 0 | 1 | 3 | 4 |
| Función en este bloque | Ganancia inicial | 50% | 25% | Bloque siguiente |

Los módulos nativos producen la misma ganancia en cada muestra del primer bloque. Otra pista guardada provoca una colisión al redondear las posiciones exactas 2 y 2,5. La referencia la rechaza antes de aplicarla. La prueba cubre una pista numérica escalonada con valor inicial explícito en la muestra absoluta 0. [Borrador del contrato](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

Ambos SDK también comparan los bloques posteriores. Cada bloque hereda la última ganancia anterior a su inicio y obtiene el desplazamiento de sus puntos restando el inicio absoluto. Un punto al inicio cambia el valor en el desplazamiento 0. Un bloque sin puntos mantiene la ganancia y no requiere propuesta.

| Inicio absoluto | Ganancia justo antes (%) | Cambios dentro del bloque (desplazamiento → ganancia %) |
|---:|---:|---|
| 0 | 100 | 1 → 50, 3 → 25 |
| 1 | 100 | 0 → 50, 2 → 25, 3 → 0 |
| 2 | 50 | 1 → 25, 2 → 0 |
| 4 | 25 | 0 → 0 |
| 5 | 0 | Ninguno |
| 8 | 0 | Ninguno |

Cada módulo nativo renderiza en una instancia los bloques consecutivos que empiezan en 0, 4 y 8. La prueba compara la ganancia heredada antes de cada bloque. El punto de la muestra absoluta 4 silencia el segundo bloque desde su primera muestra. El tercero permanece en silencio sin eventos.

| Inicio absoluto | Salida mono VST3 / izquierda CLAP | Ganancia final (%) |
|---:|---|---:|
| 0 | 1, 0.5, 0.5, 0.25 | 25 |
| 4 | 0, 0, 0, 0 | 0 |
| 8 | 0, 0, 0, 0 | 0 |

Si el segundo bloque declara erróneamente una ganancia actual del 100 %, ambos módulos lo rechazan después de renderizar el primero.

La misma prueba salta a la muestra absoluta 2. Una instancia temporal abre el estado nativo guardado, ajusta al 50 % la ganancia sostenida y captura el estado preparado. La instancia de reproducción lo restaura antes de procesar. La salida mono de VST3 y la izquierda de CLAP son `0.5, 0.25, 0, 0`. Se rechazan antes de renderizar la instancia sin preparar, el estado original del 100 % y el estado del otro formato. La referencia prepara un solo control sin historial de señal. Los efectos con historial requieren su propio procedimiento reproducible para preparar la reproducción desde otra posición.

<a id="edit-and-undo-a-saved-device-automation-point"></a>
## Modificar y deshacer un punto de automatización guardado

Compila el módulo de prueba VST3 anterior con `-DOSTF_VST3_AUTOMATION_FIXTURE` y ejecuta `python examples/sdk/tools-editing/check_saved_automation_edit.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE`. Ambos SDK preparan el cambio del valor normalizado de 0,25 a 0,125 en el Source Tick 4 del carril escalonado de VST3. La prueba vuelve a abrir ambos paquetes, verifica que los miembros ajenos al cambio conservan sus bytes y comprueba la ganancia de audio de VST3 al 12,5 % y de CLAP al 25 % original.

```mermaid
flowchart LR
  Original["OSTFP · VST3 point 0.25"] --> Staged["Stage point 0.125 · update digest"]
  Staged --> Saved["Host commits · reopen revision 2"]
  Saved --> Undo["Fresh process · Undo restores original ZIP"]
```

El host confirma en SQLite si la revisión original sigue vigente. Después de reabrir el punto de guardado, Undo restaura todos los bytes del ZIP original y la ganancia VST3 del 25 %. [Contrato de la API](../../../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

TypeScript y Python negocian el mismo cambio guardado y codifican la misma propuesta. Antes de prepararla, el host comprueba el carril y el tick autorizados, la revisión base, la huella del ZIP y el valor anterior del punto. Al confirmar vuelve a comprobar el permiso. El ejemplo revoca el permiso después de preparar el cambio y también prueba que un guardado competidor del carril CLAP se adelante a la confirmación. La propuesta que pierde carece de recibo y de Undo. [Operación negociada](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

<a id="insert-a-saved-device-automation-point"></a>
## Insertar un punto de automatización guardado

El mismo verificador inserta 0,125 en el Source Tick 2 del carril VST3. Ambos SDK preparan el mismo ZIP de prueba. En el cuadro de audio 2, la ganancia VST3 cambia de 0,5 a 0,125 y la salida CLAP se mantiene. Undo restaura el ZIP y el sonido originales. Si se guarda primero otro cambio de CLAP, el host rechaza el ZIP anterior, inserta en el ZIP ganador y permite deshacer la inserción conservando el otro carril.

[SDK API](../../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

<a id="remove-a-saved-device-automation-point"></a>
## Eliminar un punto de automatización guardado

El [verificador de automatización](../../../../../../examples/sdk/tools-editing/check_saved_automation_edit.py) elimina el punto en el Source Tick 1. VST3 y CLAP conservan la ganancia anterior en los cuadros 1 y 2 y aplican el punto existente en el cuadro 3. El otro carril y los miembros ajenos al cambio conservan sus bytes. Otras pruebas eliminan puntos iniciales y finales, comprueban el caso sin un valor inicial disponible y verifican que se rechace eliminar el único punto restante.

El Undo persistente del host restaura los bytes originales del ZIP y el audio VST3. [SDK API](../../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="request-an-insertion-at-an-empty-source-tick"></a>
### Solicitar una inserción en un Source Tick libre

El Tool negocia `insert-saved-device-automation-point` con las capacidades `saved-automation-insert` y `edit-transaction` del host. Propone `before: null` y un `after` normalizado para el carril, Source Tick, huella y revisión revisados. El verificador compara la codificación de ambos SDK y prueba la vista previa, la revocación del permiso, Apply y Undo exacto. Si otro guardado ocupa el mismo tick después de preparar la propuesta, esta pierde y carece de Undo. Una nueva propuesta para ese tick devuelve `occupied-point`.

Con el módulo de perfil para Windows recompilado, `--vst3-tool $VstHost $VstFixture` solicita la inserción por la interfaz de propuestas VST3 compartida. Los bytes de la respuesta coinciden con ambos SDK. El Tool rechaza otro carril o un `before` numérico. El host aplica y guarda la propuesta únicamente tras completar sus propias comprobaciones.

La reproducción de Project Sync comprueba 13 puntos de guardado. El observador de VST3 lee `null` en el tick libre, `0.125` tras insertar y `null` después de Undo. Una inserción competidora gana con `0.375`. El editor CLAP conserva su selección y lee en segundo plano los valores autorizados. Las vistas previas y las propuestas rechazadas conservan la última revisión publicada. Con `--vst3-sync`, dos Tools VST3 activos reproducen los bytes exactos de las vistas autorizadas de ambos SDK.

<a id="request-removal-of-a-saved-device-point"></a>
### Solicitar la eliminación de un punto guardado

El Tool VST3 de referencia anuncia `remove-saved-device-automation-point` y devuelve el valor normalizado revisado en `before`, junto con `after: null`. Si un guardado competidor cambia el punto de 0,5 a 0,75 antes de confirmar la eliminación, el host conserva 0,75 y rechaza la propuesta anterior. Tras revisar de nuevo, se puede confirmar la eliminación y Undo restaura exactamente el ZIP ganador.

<a id="sync-removal-of-a-saved-device-point"></a>
<a id="synchronize-removal-and-undo"></a>
### Sincronizar la eliminación y Undo

Con el comando de guardado anterior y las opciones `--vst3-tool` y `--vst3-sync`, dos Tools VST3 activos reproducen 12 puntos de guardado de cada SDK. La eliminación guardada aparece como `null`, Undo restaura el punto y un cambio competidor ganador aparece como `0.75`. El editor CLAP conserva su selección. La vista previa, la revocación, las propuestas obsoletas o competidoras y el rechazo al eliminar el último punto no provocan lecturas adicionales.

<a id="request-a-saved-point-edit-from-vst3"></a>
## Solicitar una edición de un punto guardado desde VST3

En Windows, añade `--vst3-tool TOOL_LOADER TOOL_FIXTURE` al comando de edición guardada. Sigue la [compilación del cargador VST3 y del módulo de prueba de perfil](#run-the-windows-vst3-comparison). El host descubre la operación y envía el proyecto, la revisión, el resumen del ZIP, el carril, el Tick y el valor actual. El módulo VST3 en ejecución propone la mitad del valor actual. Los bytes de su respuesta coinciden con la propuesta codificada en ambos SDK.

El host comprueba que el Tool devolvió el contexto original y usa su respuesta para las comprobaciones de permiso, guardado, audio y Undo. El módulo de prueba rechaza las solicitudes para el carril CLAP y el host rechaza una respuesta con la revisión base sustituida. El host controla la escritura del ZIP.

El mismo comando prueba un guardado competidor de CLAP y una propuesta nueva de VST3. El host descarta la propuesta antigua y solicita otra con la revisión actual y el resumen del ZIP.

| Revisión de guardado | Cambio guardado | Ganancia VST3 | Ganancia CLAP |
|---:|---|---:|---:|
| 1 | Abrir el proyecto | 25% | 25% |
| 2 | Guardado competidor de CLAP | 25% | 12.5% |
| 3 | Confirmar una propuesta nueva de VST3 | 12.5% | 12.5% |
| 4 | Deshacer la edición de VST3 | 25% | 12.5% |
| 5 | Confirmar la propuesta VST3 tras Undo | 12.5% | 12.5% |

La revisión 4 restaura byte por byte el ZIP de la revisión 2. Aunque el resumen del ZIP coincide, la propuesta emitida en la revisión 2 quedó obsoleta. El verificador comprueba con el módulo real que se conserva el audio CLAP y compara las vistas autorizadas de Project Sync en ambos SDK.

<a id="sync-saved-automation-after-commit"></a>
## Sincronizar la automatización guardada tras confirmar

SDK 1.x admite un punto de paso del dispositivo numérico por edición en un OSTFP compatible con un compañero de sesión de producción. Dirija el carril por ID y utilice un integer Fuente no negativo seguro Tick. Insertar sólo en una garrapata vacía. Reemplazar o eliminar sólo un punto existente. Los valores varían de 0 a 1 inclusive. Retirar el último punto es rechazado. Después de eliminar el primer punto, la línea de referencia antes del siguiente punto no se resuelve.

Los escritores devuelven los bytes candidatos. Rechazan una identidad ZIP estable y preservan los bytes originales en un reemplazo sin cambios. El anfitrión de referencia comprueba la revisión guardada incluso después de un Deshacer exacto. Sólo booleano `true` confirma un permiso de ahorro o subvenciones. Los anfitriones que suministran cadenas o números deben pasar booleanos explícitos. Las firmas SDK no cambian.

- japonés — La adición es vacía, cambiante o eliminatoria está sujeta a los puntos existentes.Utilice un valor falso para aprobar y escribir permisos.No puede reutilizar las propuestas antiguas incluso si regresa al contenido original con Deshacer.
- Español — Inserte en un garrapata libre y cambie o borre un punto existente. Use booleanos para confirmar y autorizar. Tras deshacer debe renovar la propuesta.
- 简体中文 — Inserta solo con garrapatas vacías. Actualizar o eliminar los puntos existentes solamente. Los valores de confirmación y permiso deben ser booleanos. Presentar una nueva propuesta después de Undo.

Después de la construcción TipoScript, ejecutar `python tools/check_selected_velocity.py --operation points` para la rueda instalada y el paquete npm. La prueba compara los bytes ZIP completos para las tres ediciones, rehúsa donaciones no-boolean, reopens SQLite y comprueba exactamente Undo. Utiliza estados de fijación opaca. Los cheques nativos a continuación miden por separado audio y notificaciones.

La misma reproducción carga los puntos de guardado confirmados en SQLite en los hosts de Project Sync de ambos SDK. El editor mantiene su selección CLAP mientras se actualiza en segundo plano el punto de VST3 en el Source Tick 4.

| Punto de guardado | Valor observado de VST3 | Alcance del editor | Revisión notificada |
|---|---:|---|---|
| Apertura, vista previa y edición denegada | 0.25 | Ambos carriles | Ninguna |
| Edición confirmada | 0.125 | Ambos carriles | 2 |
| Alcance reducido y solicitud obsoleta rechazada | 0.125 | Título del Score | Ninguna |
| Undo confirmado | 0.25 | Título del Score | 3 |

Otra reproducción confirma que el cambio CLAP ganador genera un solo aviso y que el cambio competidor de VST3 no genera otro. Se rechazan respuestas antiguas, ID de suscripción retirados y avisos duplicados. La prueba ejecuta los hosts y los clientes de los SDK en procesos de referencia.

En Windows, añade `--vst3-sync SYNC_HOST SYNC_FIXTURE` al comando de edición guardada. Compila la [sonda ABI de Project Sync y el módulo de prueba de perfil](#verify-the-native-project-sync-binding). La sonda reproduce dos trazas de siete etapas de cada SDK con dos Tools VST3 activos. Comprueba los bytes exactos de las vistas, qué revisión causa cada actualización, la revocación de la fuente al reducir el alcance y el rechazo de una respuesta tardía. En la traza de guardados competidores, la edición perdedora y el reintento obsoleto tras Undo no provocan lecturas de la vista. Cada revisión nueva confirmada sí provoca una lectura.

Usa el siguiente comando para ejecutar conjuntamente las dos comprobaciones nativas. Asigna a las variables de PowerShell las rutas de los ejecutables y módulos de cada compilación.

```powershell
python examples/sdk/tools-editing/check_saved_automation_edit.py $VstHost $VstAutomation $ClapHost $ClapGain `
  --vst3-tool $ToolLoader $ToolFixture --vst3-sync $SyncHost $SyncFixture
```

<a id="compare-score-edits"></a>
## Comparar los resultados de editar el Score

<a id="score-workspace--python-cli-preview"></a>
### Espacio de trabajo de puntuación · Python CLI vista

Instala la rueda de desarrollo en un entorno Python 3.11+ limpio. El siguiente ejemplo PowerShell utiliza un directorio fresco que contiene un archivo Core 6.0.0 compatible llamado `song.ostf`. Prepárate. `velocity.json` con los cambios propuestos. El ejemplo asume que la nota nombrada actualmente tiene velocidad 100. Utilice los IDs reales y el valor de su puntuación.

```json
[{"noteId":"lite.note.2.1","before":100,"after":90}]
```

```powershell
$opened = ostf-score-edit init edits.sqlite song.ostf | ConvertFrom-Json
$editArgs = @('edits.sqlite', 'edit-note-velocity', 'velocity.json',
              '--track', 'lite.melody', '--clip', 'lite.clip.2', '--note', 'lite.note.2.1',
              '--base', $opened.base)
$review = ostf-score-edit preview @editArgs | ConvertFrom-Json
$review | ConvertTo-Json -Depth 8
```

Después de comprobar los IDs, antes y después de que los valores y candidatos digieran, ejecute los siguientes comandos para guardar, exportar y restaurar el original.

```powershell
$saved = ostf-score-edit apply @editArgs --approve $review.approval | ConvertFrom-Json
ostf-score-edit export edits.sqlite changed.ostf --base $saved.base
$restored = ostf-score-edit undo edits.sqlite --base $saved.base | ConvertFrom-Json
ostf-score-edit export edits.sqlite restored.ostf --base $restored.base
```

| Etapa observada | Revision | Velocity | Deshacer disponible |
|---|---:|---:|---|
| Abrir y previsualizar | 1 | 100 | No |
| Aplicar y reabrir | 2 | 90 | Yes |
| Deshacer y reabrir | 3 | 100 | No |

- japonés — En el desarrollo Python CLI, ahorre a SQLite para trabajar sin cambiar el original.Aplicar sólo la propuesta propuesta, y devolver el anterior a la columna de byte original incluso después de reiniciar.Incluso si el original se cambia por separado después de importar, no se reflejará en la versión de trabajo.
- Español — La CLI preliminar de Python guarda una copia en SQLite. Revise la propuesta antes de aplicarla. Al volver a abrir puede des hacer el último cambio y recuperar los bytes originales. La copia es independiente del archivo importado.
- 简体中文 — El desarrollo Python CLI almacena la copia de trabajo en SQLite. Revisión antes de aplicar. Después de la reapertura, puede deshacer el último cambio.

[Referencia y límites del comando](../../../sdk/python/README.md#score-workspace--python-cli-preview) · [Consumidor independiente](../../../../../../examples/sdk/tools-editing/check_save_contract.py)

Run `python tools/check_selected_velocity.py --operation save` desde la raíz del repositorio para construir e instalar la rueda y ejecutar el comando real. Los seis casos de Windows x64 cubren velocidad, divisiones y escalas en Core y puntuación-sólo OSTFP. Cada razas dos escritores y verifica la negación definitiva, el contenido reabierto y el Undo byte-exact. Los casos de velocidad también simulan una escritura SQLite fallida. La rueda 1.1.27 publicada y el host de referencia JavaScript no proporcionan este CLI.

<a id="adding-scales--stable-sdk-1x-contract"></a>
### Agregar escalas · contrato estable SDK 1.x

Revisión de uso 1 `edit-scale` con `harmony-range` para agregar una escala de tiempo sobre una
el acorde existente. El [Python](../../../sdk/python/README.md#scale-additions)
y [TypeScript](../../../sdk/typescript/README.md#scale-additions) raíces de paquetes
cover supported Core 5.4.0 and 6.0.0 scores and score-only OSTFP projects.
Los nombres públicos existentes y los tipos de retorno permanecen disponibles.

Para una selección de Score Tick 480 hasta 960, un acorde que comienza en 470
y terminando a 500 aparece en el contexto. La propuesta que figura a continuación añade un menor
para la selección completa. Una escala existente que termina en 480 o comienza en 960
permanece intacto.

```json
[{"id":"profile.scale","start":480,"duration":480,"tonic":{"step":"A","alter":0},"intervals":[0,2,3,5,7,8,10]}]
```

| Step | Resultado |
| --- | --- |
| Leer y codificar | Volver PPQ, el rango medio abierto e intersección de acordes y escala colocaciones en orden guardado. |
| Parse | Requiere un array no vacío, único IDs, garrapatas integrales y duración positiva dentro del rango. La tónica es A–G con alteración del entero2 a 2. Las intervalaciones son números enteros distintos 0–11 incluido 0. |
| Stage | Revise la revisión en vivo y todas las colocaciones de escala existentes. Se permiten intervalos adyacentes. Un solapamiento de un solo golpe rechaza el lote. |
| Write | Compruebe la identidad de la fuente, las colocaciones de acordes y los IDs frescos. Apéndice en orden de propuesta, manteniendo las fichas de puntuación existentes. El anfitrión comprueba la frescura de nuevo antes de comprometerse y Deshacer. |

Utilice un nuevo ID de 1–128 caracteres ASCII comenzando con una letra o dígitos,
seguido de letras, dígitos o `._:-`. Los escritores ahora se reservan `id`
campos incluyendo referencias a lo largo de la puntuación, saltando opaco
`extensions` cargas de pago. Un ID conflictivo requiere una nueva propuesta.
Uso `SDK.INVALID_ARGUMENT` para diagnosticar un rango o revisión inválido,
`SDK.INVALID_STRUCTURE` para las colocaciones, superposiciones o ID conflictos,
`SDK.STALE_ARTIFACT` para un cambio de revisión o fuente, y `SDK.RESOURCE_LIMIT`
cuando el contexto o la propuesta excede 65.536 UTF-8 bytes.

Este contrato abarca adiciones. Sustitución, eliminación, cambios clave,
documentos dependientes, transporte y almacenamiento DAW tienen alcances separados.
El diagrama de comparación existente se aplica porque el flujo de transacción no se cambia.

- Japonés Lea el rango especificado y el código ponderado y la escala en el orden de ahorro.En el ejemplo, agregue una escala en un menor de 480 garrapatas a 960 garrapata.Usted puede compartir los límites entre las secciones existentes.Si se superpone una garrapata, o si se especifica el ID usado, se rechazará inmediatamente.
- English Se leen los acordes y escalas que cruzan la selección en el orden guardado. Se añade la menor desde el tick 480 hasta el 960, sin incluirlo. Se admite el contacto entre extremos. Un solapamiento o un ID ocupado rechaza el lote.
- Leer acordes y escalas superpuestas en orden salvado. El ejemplo añade Un menor natural de la garrapata 480 a 960 exclusiva.

El [cheques SDK instalados](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51268778704) aprobado en Windows Server 2022 y Ubuntu 24.04 con Python 3.12 y Nodo 22.13.1. Windows x64 también pasó la comparación de referencia VST3 separada.

Ejecute el [Python consumidor](../../../../../../examples/sdk/tools-editing/check_scale_contract.py) y [Node consumer](../../../../../../examples/sdk/tools-editing/scale-contract.mjs)
contra SDKs recién empaquetados.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation scale
```

<a id="selected-note-velocity--stable-sdk-1x-contract"></a>
### Velocidad de nota seleccionada · contrato estable SDK 1.x

Uso `edit-note-velocity` revisión 1 con `note-selection` para suavizar un acorde sin
notas móviles. Este contrato abarca el [Python](../../../sdk/python/README.md#selected-velocity)
y [TypeScript](../../../sdk/typescript/README.md#selected-velocity) raíces de paquetes para
Notas directas de una Pista y Clip en soporte 5.4.0 o 6.0.0 Core y sólo puntuación
Entradas de OSTFP. Conserva los nombres de las funciones existentes. Las herramientas opcionales
transporte, comp y toma resolución, múltiples clips, dependencias externas y
La persistencia y la implementación de Deshacer de cada DAW tienen alcances separados.

| Entrada o acción | Resultado |
| --- | --- |
| Seleccione IDs únicas en cualquier orden | El anfitrión envía notas en orden Clip. Una propuesta puede cambiar un subconjunto. |
| `[{"noteId":"n1","before":60,"after":70},{"noteId":"n2","before":null,"after":50}]` | Reemplazar 60 con 70 y añadir 50 sólo si n2 no tenía velocidad de ataque. |
| Valor inalterable, incluido `6.00e1` → 60 | Mantenga la ortografía numérica original. Una propuesta totalmente inalterada no crea ninguna entrada de host Undo. |
| Pista o clip ambiguo perdido o ambiguos | `SDK.UNRESOLVED_RESOURCE` |
| Selección vacía o duplicada, nota seleccionada desconocida, cambio de selección externa o edición vacía | `SDK.INVALID_ARGUMENT` |
| Velocidad estanca o identidad de archivo desajustada | `SDK.STALE_ARTIFACT` |
| ID de propuesta duplicada, velocidad de ataque inválida o punto final de desviación retenido fuera de 1–127 | `SDK.INVALID_STRUCTURE` |
| Propuesta superior a 65.536 UTF-8 bytes | `SDK.RESOURCE_LIMIT` |

Validar cada cambio antes de devolver a un candidato. Preserve los bytes afuera
fichas de puntuación modificadas, incluyendo datos desconocidos permitidos por la política de edición. El
host verifica la identidad del proyecto y la revisión de nuevo en commit. Una edición compitiendo
previene el compromiso o Deshacer. Los pines de archivo se actualizan ahorrándose. Undo restaura el
bytes originales en los anfitriones de referencia. Los calladores existentes deben eliminar duplicados
selección IDs antes de presentar. No se necesita ningún método de renombre o migración de archivos.

- SDK 1.x admite las ediciones de velocidad de inicio en notas seleccionadas directamente dentro de un clip. Cuando el valor está ausente, use `null` . Mantenga los valores propuestos y ajustados en 1–127. Rechazar todo el lote en el desajuste y preservar el deletreo de notas sin tocar.
- English El SDK 1.x garantiza la edición de la velocidad de ataque de notas directas de un clip. Uso `null` si falta el valor previo. El valor y el resultado con escapar deben entre 1 y 127. Un conflicto rechaza todo el lote y se conserva la escritura de los valores intactos.
- SDK 1.x admite ediciones de velocidad de inicio para notas seleccionadas en un clip. Cuando el valor original está ausente, use `null`Tanto el nuevo valor como el valor ajustado deben estar en 1–127. Rechazar todo el lote en conflicto y mantener valores inalterados exactamente.

Ejecute el [consumidor independiente](../../../../../../examples/sdk/tools-editing/check_velocity_contract.py) y su
[Node counterpart](../../../../../../examples/sdk/tools-editing/velocity-contract.mjs) con SDKs recién empaquetados.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py
```

El cheque local de Windows x64 y [Windows Server 2022 y Ubuntu 24.04 pruebas de paquetes](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51262367328) 147 Casos básicos por idioma,
22 escenarios anfitriones pareados y 16 rechazos prelanzantes. No certifica
un paquete publicado. El diagrama a continuación también se aplica a la nota seleccionada
contrato porque la secuencia de solicitud y transacción no se cambia.

<a id="compare-the-three-reference-operations"></a>
### Compare las tres operaciones de referencia

Los ejemplos de JavaScript y Python ejecutan el mismo Tool de prueba. Cada host crea una solicitud a partir del mismo Score y la misma selección, valida la respuesta con su SDK, confirma la edición, vuelve a abrir el archivo guardado y restaura los bytes originales con Undo. La selección llega en orden de clics inverso y cada host recupera el orden de los Clips guardados.

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

Desde la raíz del repositorio, prepara las herramientas de compilación documentadas del SDK de TypeScript y ejecuta la comparación. El host Python importa el código fuente del SDK de esta copia del repositorio.

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| Operación | Resultado al volver a abrir |
|---|---|
| Velocidad | La velocidad de la primera nota seleccionada pasa de 100 a 90. Se conservan los demás campos y notas. |
| División | Una nota de un Clip colocado en el Score Tick 30720 se divide en dos, en las posiciones relativas al Clip 0 y 960, con un espacio entre ellas. La primera conserva el ID original. Cada host asigna un ID distinto a la segunda. |
| Escala | El Tool lee un acorde Am que se prolonga dentro de la selección y añade una escala de la menor en el intervalo seleccionado `[480, 960)`. |

El verificador compara cada resultado con el Score esperado. Compara por valor el JSON de solicitudes y propuestas, comprueba las referencias fijadas en el Manifest y verifica que Undo restaure los bytes exactos. También prueba ediciones fallidas o declinadas en ambos formatos. Trabaja sobre copias temporales de la [demo](../../../../../../examples/6.0/a-path-into-the-chorus.ostf) y prepara una entrada que solo contiene el Score al excluir las referencias de letra.

En la prueba portable, el Tool se ejecuta como un subproceso que usa la entrada y la salida estándar. Los dos hosts tienen un único escritor e introducen una revisión competidora antes de confirmar para comprobar su rechazo. En un DAW real, la misma transacción se conecta al almacenamiento atómico y al Undo de la interfaz. La comparación cubre los datos guardados.

<a id="refresh-background-harmony-after-a-commit"></a>
## Actualizar la armonía en segundo plano tras confirmar

SDK 1.x garantías serializadas in-process encuestas. Dar a cada proyecto abierto un único ID. Poll `notice` de la última **aceptadas** revisión, incluso para el remitente. Repita una encuesta perdida. On `notify`, ocultar la vieja instantánea y el uso `read` y `accept` para refrescar. Un nuevo aviso eleva la revisión mínima aceptable. Desconecte a los clientes de cerca.

Publicar puntos de vista autorizados completos después de la confirmación. Un compromiso o cierre compitiendo durante los aumentos de captura `SDK.STALE_ARTIFACT`. Un nuevo conjunto de alcances aumenta `SDK.INVALID_ARGUMENT`. Tampoco publica las opiniones rechazadas. No se necesita ninguna migración de firmas. Persistencia y exterior DAWs están fuera de esta garantía.

- japonés — Reindagaremos al cliente de la última revisión.Sólo la última pantalla se utiliza para enviar notificaciones juntas.
- Español — El emisor también consulta desde la última revisión aceptadada. Si se agrupan avisos, solo se muestra la vista actualizada.
- 简体中文 — Buscar:Nota del último anuncio.

Después de la construcción TipoScript, ejecutar `python tools/check_selected_velocity.py --operation sync` para probar la rueda instalada y npm tarball. Cada consumidor revisa las 24 órdenes de cuatro avisos con respuestas en orden inverso, más una publicación concurrente.

Los dos ejemplos aplican el mismo cambio de escala en el host. El Tool que muestra notas lee la armonía actualizada sin modificar la selección. También se prueban un permiso limitado a notas, otro proyecto abierto, una propuesta obsoleta, la agrupación de avisos y Undo. Se retrasa una respuesta a ProjectSyncClient para comprobar que solo publica la vista actualizada después de recibir la revisión esperada.

```sh
node examples/sdk/tools-editing/project-sync.mjs
python examples/sdk/tools-editing/project_sync.py
```

Los dos hosts muestran las mismas revisiones para la confirmación y Undo. El cliente rechaza una respuesta obsoleta y otra dirigida a una suscripción distinta.

Con una actualización pendiente, los ejemplos envían avisos mal formados al cliente y comprueban que la lectura pendiente conserva su suscripción y revisión. La respuesta válida actualiza la vista.

La lectura pendiente se conserva ante respuestas de instantánea malformadas. Los ejemplos comprueban el diagnóstico de argumento inválido y actualizan la vista cuando llega una instantánea válida. Se ignoran las respuestas de otra suscripción, las posteriores al fin de la lectura y las recibidas tras la desconexión.

Los ejemplos también rechazan nombres de ámbito desconocidos, objetos y listas al sustituir los permisos. La suscripción original todavía puede aplicar el cambio de escala autorizado y deshacerlo. Configura las rutas de los SDK instalados para ejecutar la prueba con un paquete npm y un wheel.

| Revisión del proyecto | Armonía en segundo plano | Selección de notas |
|---:|---|---|
| 1 | Armonía original | Selección inicial |
| 2 | Escala de la menor `sync.scale` | Selección conservada |
| 3 | Undo restaura la armonía original | Selección conservada |

<a id="run-the-windows-vst3-comparison"></a>
## Ejecutar la comparación con VST3 en Windows

<a id="selected-note-splitting--stable-sdk-1x-contract"></a>
### Selección de notas · contrato estable SDK 1.x

El [Python](../../../sdk/python/README.md#selected-split) y
[TypeScript](../../../sdk/typescript/README.md#selected-split) raíces de paquetes
revisión de apoyo 1 `split-notes` con `note-selection`. Use notas directas en una
Clip of supported Core 5.4.0 or 6.0.0 scores or score-only OSTFP projects.
El dispositivo VST3 a continuación prueba una manera de llevar una propuesta. Discovery, nativo
transporte, reproducción y almacenamiento y deshacer de DAW son contratos separados.

Para un Clip comenzando en Score Tick 30720, dividir una nota sostenida en dos
ataques con una brecha. El anfitrión suministra el segundo IDAquí. `new.1`.

```json
[{"noteId":"n1","strokes":[
  {"startTick":30720,"endTick":31200,"velocity":72},
  {"startTick":31680,"endTick":32640,"velocity":88}
]}]
```

| Resultado | Clip-relative start | Duration | Attack |
| --- | ---: | ---: | ---: |
| n1 | 0 | 480 | 72 |
| Gap | 480 | 480 | — |
| nuevo.1 | 960 | 960 | 88 |

Use IDs seleccionadas únicas y intervalos de puntaje medio abierto entero. Strokes
puede tocar o dejar vacíos dentro del intervalo original. El primero guarda el
ID de origen. Reserve un ID distinto y no utilizado para cada golpe adicional en
orden de propuesta, incluso si los grupos llegan en orden Clip inversa. Use ASCII
letras o dígitos primero, luego letras, dígitos o `._:-`, hasta 128 caracteres.
Retener el lanzamiento, estado habilitado, velocidad de liberación y la desviación soportada.
Un grupo omitido, trazos vacíos o un trazo único idéntico mantiene el
bytes de notas originales. Una velocidad ausente difiere de un valor explícito.
Los nombres y firmas existentes siguen siendo válidos. Paso ID secuencias, nunca una cuerda desnuda.

| Entrada rechazada | Diagnostic |
| --- | --- |
| Revisión definitiva o cambio de identidad de origen | `SDK.STALE_ARTIFACT` |
| Selección duplicada, conteo incorrecto de identificación o nuevo ID ocupado | `SDK.INVALID_ARGUMENT` |
| Desconocido propietario o nota fuera de selección | `SDK.UNRESOLVED_RESOURCE` |
| Superposición, duración cero, accidente cerebrovascular fuera de rango o ataque fuera de 1–127 | `SDK.INVALID_STRUCTURE` |
| Desviación incompatible retenida, referencias o atributos no soportados | `SDK.UNSUPPORTED_FORMAT` |
| Propuesta de más de 65.536 bytes UTF-8 | `SDK.RESOURCE_LIMIT` |

Validar la edición completa antes de comprometer un candidato. Los cheques de host
frescura de nuevo en el compromiso y antes de Deshacer. Letra de revisión, tomar referencias
y documentos dependientes por separado. El [consumidor independiente](../../../../../../examples/sdk/tools-editing/check_split_contract.py)
y [Lector de nodos](../../../../../../examples/sdk/tools-editing/split-contract.mjs) comparar cada corte interior de un 240-tick
Nota, grupos de orden inverso, notas sin tocar y rechazo de lotes inválidos.

- Japonés Dividir las notas seleccionadas en un clip en múltiples notas que no exceden la sección original.Mantenga la primera identificación, altura de sonido y estado activo, y asigne el host que no superpone el ID para continuar.Si hay superposición o viejas propuestas entre secciones, se rechazará inmediatamente.
- English Divida notas de un clip dentro de sus intervalos originales. Se conservan la altura, la activación y el primer ID. El anfitrión asigna los demás. Un solapamiento o una revisión obsoleta impide aplicar el lote.
- Dividir notas dentro de sus intervalos originales en un clip. Parcela prestablecida, estado habilitado y primer ID. El host suministra otros IDs. Rechazar superposiciones y revisar las etapas.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation split
```

El [cheques de paquete instalados](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51266137916) aprobado en Windows Server 2022 y Ubuntu 24.04 con Python 3.12 y Nodo 22.13.1. La prueba nativa a continuación fue verificada por separado en Windows x64.

<a id="native-windows-reference-test"></a>
### Prueba de referencia de Windows nativa

Prepara LLVM-MinGW, los encabezados del SDK de VST3 y la ruta de inclusión de jsoncons 1.5.0. Asigna las rutas correspondientes a `$vstSdk` y `$jsoncons`. Compila primero el SDK de TypeScript.

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

El cargador abre el módulo compilado y llama a la interfaz de propuestas común. Para cada operación y formato se comprueban una edición correcta, una revisión obsoleta antes de confirmar, un cambio competidor antes de Undo, una propuesta declinada y una capacidad del host no disponible. El host Python reabre SQLite después de confirmar y después de Undo. El verificador contrasta la revisión guardada y comprueba que se conserva un proyecto ajeno. El host JavaScript sustituye archivos.

<a id="verify-the-native-project-sync-binding"></a>
## Verificar la integración nativa de Project Sync

Después de compilar el módulo de prueba para Windows, compila y ejecuta la prueba de sincronización. Abre dos instancias de componente del mismo módulo VST3 y comprueba las vistas después de conectar, confirmar, deshacer y desconectar.

```powershell
clang++ -std=c++17 -O2 -static -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_project_sync_vst3.cpp -o artifacts/tools-vst3-profile/project-sync-abi.exe
& ./artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

Después de compilar, ejecuta el caso OSTF independiente y después el caso OSTFP con audio y comparación con Python.

Para comparar los paquetes distribuidos, asigna a OSTF_TEST_INSTALLED_NPM y OSTF_TEST_INSTALLED_PYTHON las mismas instalaciones aisladas que usa el host que captura las pruebas. Los procesos secundarios de escritura y reapertura heredan esa selección.

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

Ejecuta `project-sync-saved.mjs` como se indica en la especificación para comparar VST3 con datos OSTF u OSTFP guardados. En el caso con audio, dos Tools leen el título y las notas seleccionadas después de recargar. El segundo cambia a las secciones y el host descarta un aviso en cola de la conexión anterior. El Tool del título conserva su suscripción. [Comandos y resultados esperados](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

El ejemplo nativo usa un [enrutador de avisos de referencia](../../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp) por Tool. Identifica la conexión al poner el aviso en cola y entrégalo por la ruta de control del host. El host administra los permisos de las fuentes y desconecta explícitamente el Tool antes de liberarlo. Un tercer Tool en otro OSTFP verifica que los avisos mezclados no crucen proyectos y que cada Tool lea una sola vez su revisión más reciente. [Diagrama del ciclo de vida](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

El caso con audio obtiene la misma propuesta de escala de una instancia VST3 en la revisión 1 con tres conexiones: retirada, de solo lectura y con permiso de edición. El host rechaza las dos primeras por permisos. Otro cambio de título avanza la revisión y vuelve obsoleta la propuesta de edición pendiente. El host vuelve a consultar el Score actual y guarda la nueva propuesta conservando el título. Si se proporciona un ejecutable de Python, ambos hosts aplican las mismas respuestas VST3 en archivos SQLite separados y comparan todos los miembros guardados y los bytes exactos de ambos puntos de Undo. [Secuencia de propuestas](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

La propuesta pendiente de la revisión 1 se rechaza incluso después de restaurar los bytes originales. Redo restaura primero el punto con el cambio de título y después el punto con el título y la escala. Cada guardado produce los mismos bytes que antes.

El mismo comando inicia `project-sync-writer.mjs` en otro proceso. Este guarda un título nuevo mientras la sesión mantiene un Redo sin guardar. El guardado y su reintento señalan un conflicto y conservan tanto el paquete nuevo de almacenamiento como las vistas locales de título y armonía.

A continuación, la sesión descarta de forma explícita la revisión local revisada y adopta el paquete guardado y su token de almacenamiento. Una petición VST3 nueva restaura la escala manteniendo el título externo. Guardar después de Undo restaura exactamente el ZIP externo.

La misma prueba reproduce las vistas y los avisos registrados por el host JavaScript en dos Tools VST3. Si se indica Python, registra su ejecución independiente, compara los avisos y las vistas de cada etapa registrada entre los SDK y reproduce sus vistas por separado. La sonda verifica cada vista y el número de lecturas.

La sonda también envía el aviso de edición de escala antes que el aviso de recarga pendiente. Una vez que los Tools obtienen la vista actualizada, los avisos duplicados y tardíos no provocan una segunda lectura.

La sonda deja la fuente de armonía en la revisión de recarga mientras avanza la del título. En una reproducción, la armonía se pone al día sin otro aviso. En la otra, se revoca la conexión pendiente y se conecta el Tool a la vista de secciones registrada por una suscripción nueva del SDK en la misma revisión. Se descartan los avisos de la conexión retirada antes y después de conectar. Al hacer Undo, el Tool lee la vista de secciones.

En la prueba de recuperación, se conserva una propuesta de escala pendiente mientras se sustituye su permiso de edición por uno de solo lectura para las secciones. Presentarla con cualquiera de los dos permisos falla antes de ejecutar el manejador. Una solicitud distinta y autorizada puede guardar el mismo cambio.

Tras restaurar el punto externo con Undo, el host intenta cambiar a un alcance de lectura desconocido. El cambio falla y el permiso original aún permite aplicar la propuesta nativa pendiente. Se comprueban una sola aplicación, el rechazo de la repetición y la restauración exacta tras Undo.

La sonda mantiene las conexiones nativas durante el cambio rechazado y comprueba que la siguiente edición y su Undo provoquen una sola lectura de la vista autorizada cada uno.

<a id="handle-delayed-notifications-and-retry-undo"></a>
### Gestionar avisos tardíos y reintentar Undo

La sonda retiene el aviso de la edición hasta después de Undo. Los Tools solicitan una sola vez la revisión 14 aunque su JSON autorizado coincida con el de la revisión 12, y descartan los avisos de edición que llegan tarde.

Si la fuente responde con la revisión 13, los Tools mantienen pendiente la petición de la revisión 14. Esto ocurre tanto si la respuesta antigua trae los datos editados como si trae los bytes restaurados.

Las pruebas de JavaScript y Python también entregan estas respuestas directamente a los clientes de sincronización del SDK. Cada cliente ignora una respuesta vigente de otra suscripción y acepta una sola vez la vista vigente de la suya.

El host mantiene una propuesta VST3 sin confirmar mientras realiza una edición y la deshace. Restaurar los bytes originales del ZIP no cambia la revisión de aquella propuesta. Una petición nueva contra la revisión actual produce la misma carga útil y puede aplicarse y guardarse con el permiso vigente.

En el primer intento, el ejemplo omite la vista de secciones. El host conserva las vistas vigentes en la revisión 14 y no envía avisos. Cuando el generador entrega todas las vistas, la misma propuesta se confirma una vez y puede guardarse y deshacerse normalmente.

La sonda comprueba que el fallo de proyección no cause lecturas y que cada Tool lea una vez al reintentar con éxito y una vez en Undo. Los dos guardados no añaden lecturas.

El host de referencia también lee las vistas suscritas mientras prepara el candidato del reintento. Rechaza otra edición, Save, la sustitución del permiso y Undo mientras el manejador JavaScript sigue activo o cuando se entra de nuevo en el manejador Python. La primera edición se confirma después normalmente.

El mismo ejemplo omite la vista de secciones en el primer intento de Undo y de Redo. Una vez que el generador devuelve todas las vistas, se puede reintentar cada acción. Guardar restaura byte por byte el OSTFP correspondiente.

La sonda de Windows comprueba que ni los cambios fallidos ni los guardados provoquen lecturas. Los reintentos válidos que alcanzan las revisiones 16 y 17 y el Undo que alcanza la revisión 18 provocan una lectura en cada Tool activo.

<a id="open-the-saved-velocity-edit-in-a-new-process"></a>
### Abrir la edición de velocidad guardada en otro proceso

La prueba de ramificación intenta editar la velocidad con VST3 después de deshacer el cambio de escala. Si faltan vistas, se conserva el Redo de la escala. Un cambio de velocidad válido desde el mismo ZIP restaurado cambia la nota de 100 a 90, elimina el Redo anterior y guarda el proyecto con el WAV intacto.

La sonda reproduce la nueva rama con suscripciones al título y a la nota seleccionada. Comprueba una lectura por revisión confirmada y ninguna adicional por un cambio fallido, un Redo anterior rechazado o un guardado.

Antes de deshacer el cambio de velocidad, `project-sync-reopen.mjs` abre el punto guardado en otro proceso Node. Lee la nota y el título mediante suscripciones nuevas, comprueba el WAV vinculado y rechaza avisos y solicitudes de lectura de la sesión anterior. El lector conserva la revisión guardada en SQLite.

Si se proporciona Python, un lector independiente de Python abre lo guardado por JavaScript y el lector de Node abre lo guardado por Python. En ambas direcciones se comparan las vistas y las identidades y se verifica el rechazo del permiso anterior.

La sonda de Windows conecta ambos Tools a las vistas devueltas de título y nota. Entrega avisos antiguos antes y después de la primera lectura nueva. Cada conexión nueva lee una sola vez, en la revisión 1.

Los dos hosts reabiertos editan el título localmente y muestran las vistas actualizadas en la revisión 2. Cada Tool lee su vista una vez. La nota conserva la velocidad 90, el WAV coincide y SQLite mantiene el punto guardado anterior.

Las referencias también prueban una escritura condicional desde el host reabierto. Cuando el host original intenta guardar su Undo con una revisión de almacenamiento anterior, la escritura falla. Otro proceso lee el título, la nota y el WAV del paquete guardado por el host reabierto.

Después de revisar y descartar su Undo local, el host original adopta el punto de guardado ganador y su revisión de almacenamiento. Las suscripciones vigentes al título y la nota reciben la revisión 25. El siguiente cambio de título se guarda como revisión 26.

La sonda VST3 comprueba que un guardado o una recarga rechazados conserven las vistas vigentes del título y la nota. La recarga confirmada y el siguiente cambio de título producen una lectura por Tool en cada caso.

<a id="recover-a-lost-save-response-by-operation-id"></a>
### Recuperar una respuesta de Save perdida mediante el ID de operación

El proceso reabierto registra el Save condicional con un ID de operación. Cuando se guarda otro título, un lector puede recuperar el recibo anterior sin escribir. Una consulta que combina el ID de la operación anterior con el paquete más reciente falla al verificar su identidad.

La prueba identifica el paquete propuesto antes de guardar e interrumpe la respuesta después de la confirmación. El host recupera el resultado mediante una consulta de solo lectura del recibo y reanuda la sesión desde el OSTFP guardado.

El ejemplo también interrumpe la operación antes de escribir en SQLite. La consulta no encuentra ningún recibo y la revisión y los bytes guardados permanecen iguales. Un reintento explícito confirma una sola vez el paquete preparado.

En otro punto de guardado, un escritor diferente guarda el mismo OSTFP exacto con otro ID de operación. Solo existe su recibo. La operación interrumpida sigue sin recibo; reintentar con la revisión anterior conserva la revisión ganadora y su ZIP.

<a id="verify-sqlite-save-and-read-isolation"></a>
### Verificar el aislamiento de las lecturas durante el guardado en SQLite

El comando de Windows para OSTFP con Python también comprueba el momento de confirmación para los escritores de Node y Python. Una transacción de lectura abierta impide que el escritor adquiera el bloqueo de SQLite que necesita para confirmar. Al cerrarla, una lectura nueva ve el OSTFP actualizado y su recibo. Si la transacción sigue abierta hasta que vence el tiempo de espera del escritor, se conserva el OSTFP anterior y no aparece un recibo nuevo. El ejemplo ejecuta ambos casos con el modo predeterminado de diario de reversión.

En una base SQLite aparte configurada en modo WAL, cada escritor confirma aunque una transacción de lectura siga abierta. Una conexión nueva del SDK lee el OSTFP actualizado y su recibo justo después de Save. La transacción que ya estaba abierta sigue viendo el archivo anterior y ningún recibo nuevo. Al iniciar otra lectura, ve la revisión nueva.

El ejemplo en modo WAL también instala un disparador de prueba aislado que aborta la inserción del recibo en el primer Save. Ambos lectores ven el OSTFP original sin un recibo nuevo. Al retirar el disparador y reintentar el mismo Save, se comprueba un solo avance de revisión y un recibo correspondiente.

Con la lectura original aún abierta, el ejemplo guarda un segundo título con otro ID de operación. Una conexión nueva recupera por separado ambos recibos y lee el segundo paquete como OSTFP actual. Rechaza las consultas que intercambian las identidades de los paquetes entre los recibos.

En otro punto WAL, cada host reabierto guarda un cambio de título, guarda su Undo como tercera operación y su Redo como cuarta. El primer Save y Undo comparten exactamente los bytes del OSTFP; el segundo Save y Redo también. El ejemplo comprueba los cuatro recibos y confirma que escribir con la revisión anterior correspondiente entra en conflicto tanto después de Undo como después de Redo.

El comando usa el modo `--wal-sync` de la sonda recompilada para reproducir las siete etapas WAL registradas por cada SDK. Comprueba las vistas de título y nota en dos instancias VST3 y espera una lectura al conectar, editar, deshacer y rehacer. Los Save intermedios no aumentan las lecturas.

<a id="refresh-wal-views-after-delayed-notifications"></a>
### Actualizar las vistas WAL tras avisos tardíos

El mismo modo ejecuta una segunda reproducción que retiene el aviso de Undo hasta que los Tools leen Redo. Cada Tool mantiene la vista anterior mientras espera, lee la revisión 4 una sola vez y conserva esa vista al recibir el Undo tardío y el Redo duplicado.

Una tercera reproducción mantiene la fuente de notas en la revisión 3 de Undo mientras el Tool del título lee la revisión 4 de Redo. La sonda comprueba dos lecturas pendientes de notas y un tercer intento que devuelve los bytes esperados, pero con la revisión anterior. Solo la respuesta con la revisión correcta completa la lectura pendiente. La sonda no envía un aviso nuevo.

Otra reproducción usa la vista limitada al tono, registrada tras sustituir la suscripción de notas del SDK. La sonda conecta esa fuente mientras la lectura de la nota completa sigue pendiente. Comprueba que se descarte el aviso en cola y que la fuente retirada no reciba más peticiones aunque se ponga al día. La vista del título permanece en la revisión 4.

La misma reproducción aplica y guarda un cambio de título posterior con su permiso vigente. Los dos Tools activos actualizan una vez en la revisión 5. El Tool de tono sigue limitado al tono y guardar no añade lecturas.

<a id="apply-an-edit-after-changing-project-sync-grants"></a>
### Aplicar una edición después de cambiar los permisos de Project Sync

Antes de ese cambio, ambos hosts envían la misma propuesta y el mismo ID por la suscripción de notas retirada y por la suscripción de solo lectura de tono. Ambos intentos se rechazan sin llamar al manejador de edición. Se mantienen la revisión 4, su recibo y los recuentos de lectura. La suscripción vigente al título sí aplica la misma propuesta.

Tras guardar correctamente, la referencia reenvía la propuesta aplicada con la revisión actual del proyecto y el permiso vigente de edición del título. Ambos SDK devuelven `SDK.IDEMPOTENCY_CONFLICT`. El recibo y el OSTFP guardados se conservan, y la reproducción de Windows no lee otra vista.

Tras el rechazo, envía otro título con un ID de propuesta nuevo. La referencia verifica el nuevo OSTFP guardado y los recibos de ambos cambios de título. Los dos Tools activos leen una vez en la revisión 6 del proyecto. Guardar no añade otra lectura.

Cada SDK abre el punto WAL del otro desde un proceso independiente. Las suscripciones nuevas de título y de solo tono empiezan en la revisión 1 del proyecto, mientras el ZIP guardado y los dos recibos recientes conservan sus respectivas revisiones de almacenamiento. Repetir los avisos retirados de revisión 6 antes y después de la lectura inicial de VST3 no provoca otra lectura.

El proceso reabierto envía dos veces la misma propuesta de título en la revisión 1 del proyecto, primero con el permiso retirado y luego con el nuevo. El primer intento se rechaza sin editar ni crear recibo. El permiso nuevo aplica el cambio en la revisión 2 y guarda contra la revisión de almacenamiento de la reapertura. Los dos Tools nativos se actualizan una vez por la edición y no vuelven a leer al guardar.

Otro escritor guarda antes un título distinto a partir del mismo punto. El Save obsoleto del host reabierto conserva su edición local en memoria y el OSTFP ganador en el almacenamiento. Una recarga normal se rechaza mientras haya cambios sin guardar. Tras descartar los cambios y recargar explícitamente, ambos Tools leen una vez la revisión nueva y la vista de tono se mantiene dentro del alcance autorizado.

Tras recargar el OSTFP ganador, un cambio nuevo de título se guarda contra su revisión de almacenamiento. El ejemplo compara los bytes del WAV original y verifica el recibo del guardado competidor y el del guardado reanudado. Los Tools leen una vez en la edición y conservan sus vistas al guardar.

<a id="recover-a-wal-save-after-rollback-and-retry"></a>
### Recuperar un guardado WAL tras la reversión y el reintento

El primer Save tras reanudar activa un disparador de prueba durante la inserción del recibo. La sonda comprueba que la edición pendiente sigue visible, que el punto guardado se conserva y que el intento no deja recibo. Al retirar el disparador y reintentar el mismo Save, la revisión de almacenamiento avanza una sola vez.

Una reproducción alternativa usa `--wal-sync-retry-conflict`. Un proceso independiente guarda otros bytes de OSTFP después de revertir la inserción del recibo y antes del reintento. Ambos SDK rechazan el Save obsoleto, conservan el OSTFP y el recibo del otro escritor, y mantienen visible la edición local sin otra lectura.

La reproducción continúa descartando explícitamente los cambios locales, recargando y editando de nuevo el título. Comprueba que el nuevo Save usa la revisión de almacenamiento del punto que se adelantó y que el reintento fallido sigue sin recibo.

Guardar Undo restaura exactamente el ZIP del guardado competidor. Consulta por separado los recibos de aquel guardado y de Undo con sus respectivos ID de operación y revisiones esperadas. Escribir usando la revisión anterior produce un conflicto aunque el paquete actual tenga los mismos bytes.

Guardar Redo restaura exactamente el ZIP editado. El ejemplo comprueba por separado los recibos del guardado competidor, la edición, Undo y Redo. También verifica el rechazo de una escritura basada en la revisión anterior de edición, aunque corresponda al mismo ZIP.

<a id="reopen-the-saved-velocity-edit"></a>
### Reabrir la edición de velocidad guardada

Después de Redo, otro editor de notas cambia la velocidad de la nota seleccionada. Los dos SDK comprueban el valor nuevo en la vista del editor. El Tool limitado al tono sigue leyendo únicamente el mismo tono. El ejemplo compara los dos ZIP guardados, verifica el WAV vinculado byte por byte y consulta el nuevo recibo de Save usando la revisión guardada de Redo.

El ejemplo intenta primero la misma propuesta desde la suscripción limitada al tono y comprueba que no se llama al manejador de edición. El host conserva el Redo guardado y no envía avisos. El editor autorizado aplica después el mismo contenido con el mismo ID de propuesta.

El otro SDK vuelve a abrir el punto final en un proceso independiente y lee cada alcance nuevo en la revisión 1. Se rechazan los ID y los avisos de la sesión anterior. El lector comprueba la velocidad guardada, que el tono y el WAV sigan iguales y los recibos del Redo y del guardado de la velocidad.

La reproducción VST3 de Windows usa las vistas de nota y de solo tono que el lector registró tras volver a abrir. Las dos instancias leen una vez la revisión 1 y rechazan los avisos pendientes de revisión 10 de las conexiones anteriores.

La sonda retiene la instantánea inicial de la nota durante dos intentos de lectura. El Tool de solo tono obtiene la vista al primer intento y la conserva. El Tool de nota lee una vez cuando la instantánea está disponible, sin recibir otro aviso.

El proceso reabierto edita el título y guarda contra el punto de la edición de velocidad. Las dos instancias VST3 nuevas leen una vez la revisión 2. El ejemplo compara el ZIP nuevo con el resultado esperado y verifica el recibo del Save nuevo y el recibo anterior de velocidad.

El mismo proceso guarda Undo y restaura exactamente el punto de la edición de velocidad. Las dos instancias VST3 leen una vez la revisión 3 y conservan sus vistas al guardar. El ejemplo comprueba por separado los recibos de velocidad, de la edición del título y de Undo.

El mismo proceso guarda Redo. Las dos instancias leen una vez la revisión 4 y guardar no provoca una lectura adicional. El ejemplo compara el ZIP exacto del título, verifica el recibo de Redo y confirma que escribir desde la revisión anterior del mismo título entra en conflicto.

Después, el componente VST3 real propone cambiar la velocidad de la nota de 75 a 65. Los dos SDK rechazan la propuesta con acceso de solo tono, la aceptan una vez con el permiso de notas y guardan bytes idénticos de OSTFP con el WAV original. El componente conectado devuelve la misma propuesta durante la reproducción nativa y las dos vistas avanzan una vez a la revisión 5.

<a id="resolve-concurrent-saves-using-the-same-operation-id"></a>
### Resolver guardados simultáneos con el mismo ID de operación

El mismo comando inicia a la vez dos procesos de guardado preparados. Con el mismo ID de operación, revisión base y OSTFP propuesto, una sola escritura devuelve a ambos la misma revisión guardada. Luego envía otros bytes válidos de OSTFP con ese ID desde cada entorno y verifica `SDK.IDEMPOTENCY_CONFLICT`, los bytes guardados exactos y el recibo original.

Con un punto de guardado nuevo y un ID de operación común, el comando inicia los dos procesos con OSTFP distintos. Solo uno guarda con éxito. El ZIP y el recibo almacenados corresponden a la petición ganadora. Se rechaza la consulta del recibo con los bytes de la petición que perdió.

<a id="run-a-third-party-host-adapter"></a>
## Probar el adaptador de un DAW externo

Usa la compilación de Windows descrita arriba. Implementa un comando que reciba exactamente tres argumentos finales después de las opciones del adaptador: el archivo de proyecto de trabajo, el JSON del caso y un directorio de salida. Cada caso recibe un directorio nuevo. Trabaja solo con los proyectos entregados.

```powershell
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

Añade `--adapter-arg VALUE` para cada argumento que deba ir antes de las tres rutas de prueba. Lee `operation`, `target`, `noteIds`, `startTick`, `endTick`, `mode` y `native` del JSON del caso. Las dos rutas de `native` identifican el cargador y el módulo suministrados. Para verificar la integración, usa el módulo a través del transporte del DAW. El cargador está disponible para comparar.

| Caso | Acción y resultado esperado |
|---|---|
| `commit` | Confirma la propuesta, guarda y vuelve a abrir en el DAW, y ejecuta Undo una vez. Devuelve `committed-and-undone`. |
| `stale` | Después de preparar el candidato, publica el proyecto competidor válido de `concurrent`. Rechaza el candidato anterior y devuelve `stale`. |
| `undo-conflict` | Guarda y vuelve a abrir la edición del Tool, publica el proyecto competidor de `concurrentUndo` e intenta Undo. Conserva el proyecto más reciente y devuelve `undo-stale`. |
| `decline` | Usa la selección suministrada y registra la solicitud. El módulo declina la propuesta. Devuelve `declined`. |
| `unavailable` | Omite la capacidad requerida del host y comprueba que la operación no se ofrezca como aplicable. Devuelve `unavailable` sin invocar la interfaz de propuestas. |

Guarda la solicitud real en `request.json` si se envió y la propuesta recibida en `proposal.json` cuando exista. En los dos casos que guardan una edición, exporta el proyecto realmente guardado como `saved.ostf` o `saved.ostfp` y extrae el Score tras reabrirlo como `reopened.ostf`. Exporta el estado final al archivo de trabajo. El verificador compara el contenido musical, los vínculos del paquete y los miembros ajenos al cambio. Acepta otro ID único para la segunda nota resultante de una división.

Escribe en la salida estándar un objeto JSON con el resultado observado y el número de entradas en el historial de Undo del host antes del intento, después del intento y después de Undo. Cuenta solo las transacciones del Tool en el proyecto probado. Una confirmación seguida de un Undo correctos tiene el siguiente formato.

```json
{"status":"committed-and-undone","undoDepth":[0,1,0]}
```

El verificador solo escribe el informe si todos los casos pasan. Identifica por SHA-256 el verificador, el ejecutable del adaptador y el binario VST3, y registra la compilación del host, las entradas y los resultados observados. Conserva los registros del DAW para acreditar la integración con un host independiente.

Añadir `--artifacts` con un directorio nuevo para conservar ambos proyectos de entrada, las solicitudes y propuestas exactas, las partituras guardadas y reabiertas y las exportaciones de trabajo finales. Las rutas incluyen los nombres de los casos de prueba. Guarde juntos el informe y el directorio. El verificador conserva solo los archivos que utiliza y limita cada archivo a 4 MiB. La revisión sin conexión aplica el mismo límite al contenido descomprimido. La referencia nativa de Python comprueba directamente su fila SQLite durante la ejecución.

```powershell
python examples/sdk/tools-editing/check.py --verify-evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

La verificación sin conexión comprueba las huellas del informe, compara por valor el JSON registrado por ambos anfitriones y contrasta el proyecto guardado y la partitura reabierta con la edición esperada. También comprueba las exportaciones finales y los recuentos de Deshacer declarados. Para documentar una DAW externa, conserve sus registros de transacciones junto al directorio de exportación.

Las verificaciones en vivo y sin conexión derivan la solicitud de la partitura original y de la selección del caso. Comparan la propuesta con el resultado esperado, incluidos los casos deliberadamente no válidos. La comparación conserva el orden de los arreglos y rechaza las claves JSON duplicadas.

<a id="check-a-preview-that-is-cancelled-before-apply"></a>
### Comprobar una vista previa cancelada antes de aplicar

Añadir `--require-preview` a una ejecución en vivo para incluir un caso de vista previa por operación y formato de archivo. Para `mode: "preview"`, prepare la propuesta mediante la vista previa de la DAW y exporte el candidato como `preview.ostf` o `preview.ostfp`, y capture el proyecto de trabajo persistido durante la vista previa como `preview-working.ostf` o `preview-working.ostfp`. Cancele la vista previa y devuelva `previewed`. Indique la profundidad de Deshacer de la herramienta antes de la vista previa, durante ella y tras cancelarla. Los tres recuentos deben coincidir. La exportación final y la captura de la vista previa deben coincidir con el original byte a byte. El candidato debe contener la edición esperada.

```powershell
python examples/sdk/tools-editing/check.py --require-preview --evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
python examples/sdk/tools-editing/check.py --require-preview --verify-evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
```

La opción también funciona con el comando del adaptador externo. Omítala si el adaptador solo admite la matriz original. La verificación sin conexión usa los recuentos de Deshacer y las capturas exportadas. Conserve los registros de vista previa y persistencia del anfitrión si documenta una ejecución de una DAW.

<a id="check-apply-from-an-observed-preview"></a>
### Comprobar la aplicación desde una vista previa observada

Añadir `--require-preview-apply` para añadir un caso de aplicación por operación y formato de archivo. En `mode: "preview-apply"`, exporte los mismos archivos de vista previa que en el caso de cancelación. Registre `previewUndoDepth` en ese momento y luego aplique, guarde, reabra y deshaga con el anfitrión. Devuelva `committed-and-undone` con las tres observaciones habituales de `undoDepth` . La vista previa debe conservar el proyecto de trabajo y la profundidad de Deshacer. La partitura guardada y reabierta debe contener la edición mostrada. El adaptador puede asignar el ID único del segundo fragmento al aplicar. Los anfitriones de referencia guardan los bytes exactos del candidato.

```powershell
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --verify-evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
```

La CI de distribución del SDK ejecuta estas pruebas portables del perfil de edición en Linux y macOS. Cada ejecutor publica su informe y sus exportaciones. Un trabajo independiente en Linux contrasta ambas descargas con el verificador del código fuente, sin iniciar los anfitriones.

<a id="run-an-external-adapter-over-standard-io"></a>
### Ejecutar un adaptador externo mediante entrada y salida estándar

Omit `--vst3` para usar la herramienta de entrada y salida estándar con un adaptador externo. El JSON del caso proporciona `stdioTool`, la ruta al punto de entrada JavaScript de la herramienta de prueba. Ejecútelo con Node.js y `describe` para consultar las capacidades. Para pedir una propuesta, pase el modo del caso como argumento y envíe la solicitud común exacta por la entrada estándar. Una respuesta vacía indica que se rechazó la propuesta. Use las mismas observaciones del candidato, el proyecto guardado y Deshacer que los demás casos. La matriz portátil incluye propuestas no válidas, en conflicto y sin cambios.

```bash
python3 examples/sdk/tools-editing/check.py --host-adapter "$(command -v python3)" \
  --adapter-arg examples/sdk/tools-editing/host.py --host-build "Python SDK reference adapter (fixture)" \
  --require-preview --require-preview-apply --evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
python3 examples/sdk/tools-editing/check.py --require-preview --require-preview-apply \
  --verify-evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
```

Uso `--require-undo-conflict` en los comandos en vivo y sin conexión de entrada y salida estándar para incluir la comprobación de Deshacer obsoleto. El anfitrión recibe el proyecto competidor en `concurrentUndo` después de guardar y reabrir la edición de la herramienta. Intente deshacer esa edición anterior y exporte el proyecto de trabajo resultante. El verificador espera `undo-stale`, el proyecto más reciente y una entrada de Deshacer de la herramienta conservada. Las ejecuciones VST3 ya incluyen este caso. La CI de Linux, Windows y macOS lo activa para la entrada y salida estándar.

Pasar `--adapter-arg=--sqlite` con el adaptador de referencia de Python para usar SQLite como almacén del proyecto. El adaptador lee la instantánea para la vista previa y vuelve a abrir la base para cada escritura, guardado, reapertura y Deshacer. Aplicar y Deshacer comprueban la revisión antes de reemplazar los bytes. El adaptador exporta el punto de control final al archivo de trabajo. La CI de Linux, Windows y macOS usa esta configuración para la entrada y salida estándar.

Uso `--require-sqlite-checkpoint` con el adaptador de referencia y `--artifacts` para conservar los archivos cerrados `host.sqlite` . Usa la misma opción en la comprobación sin conexión. El verificador compara la revisión y los bytes guardados con el resultado esperado y confirma que se conserva la fila del segundo proyecto. Cada plataforma verifica sus archivos antes de publicarlos. Otro trabajo de Linux verifica las tres descargas.

Usa el SHA completo del commit de Git con --source-commit para crear o verificar un informe. La reproducción comprueba el commit y el hash del verificador y, en la entrada y salida estándar, el hash de la herramienta de JavaScript. Los informes anteriores se pueden comprobar omitiendo la opción.

Para un anfitrión basado en un script, indica el archivo de entrada con --adapter-script y el intérprete con --host-adapter. El script es el primer argumento del intérprete y los argumentos del adaptador van después. El informe registra el hash de ambos archivos. Para comprobar el script al reproducir, vuelve a indicar --adapter-script. Omite la opción para verificar evidencia anterior sin el hash del script.

Añade --require-capability-refusal a los comandos de ejecución y verificación por entrada y salida estándar. Una herramienta carece de revisión común y otra anuncia la operación para un destino distinto. Ambos anfitriones deben detenerse antes de pedir una edición y conservar los bytes originales y la profundidad de Deshacer, tanto para Core como para OSTFP.

Añade --stdio-tool python para ejecutar los mismos casos con la herramienta Python. En esta prueba, stdioToolCommand contiene el intérprete y el script configurados localmente por el verificador. Los anfitriones añaden describe o el modo del caso y usan el mismo contrato de solicitudes y propuestas. Los casos JavaScript anteriores siguen usando stdioTool. La verificación sin conexión puede exigir el tipo Python y cotejar su hash.

Para probar un script de herramienta local con los anfitriones de referencia, indica su intérprete y el script. La herramienta recibe describe o el nombre del escenario como primer argumento. Debe implementar las operaciones de la prueba y devolver la edición solicitada por la salida estándar. El informe contiene los hashes del script y del intérprete. Al volver a verificar puedes cotejar el script sin iniciar el anfitrión ni la herramienta.

```sh
python examples/sdk/tools-editing/check.py --tool-interpreter INTERPRETER --tool-script TOOL --source-commit SOURCE_COMMIT --evidence artifacts/external-tool.json --artifacts artifacts/external-tool
python examples/sdk/tools-editing/check.py --tool-script TOOL --source-commit SOURCE_COMMIT --verify-evidence artifacts/external-tool.json --artifacts artifacts/external-tool
```

Para comparar dos capturas de entrada y salida estándar, coloca cada report.json junto a su directorio exports. El comparador verifica ambas capturas y coteja solicitudes, propuestas, el contenido de la partitura y Deshacer sin iniciar un anfitrión ni una herramienta. Puede variar el orden de las claves del JSON y el identificador del nuevo evento creado al dividir una nota. Ambas capturas deben cubrir los mismos casos.

```sh
python examples/sdk/tools-editing/compare_stdio_evidence.py FIRST_CAPTURE SECOND_CAPTURE
```

Añade --require-descriptor-rejection para verificar que ambos anfitriones rechazan un descriptor inválido antes de pedir una edición. La herramienta de prueba devuelve una cadena en lugar de la lista de revisiones. El caso debe devolver SDK.INVALID_STRUCTURE, conservar los bytes del proyecto y Deshacer, y no generar solicitud, propuesta, vista previa ni proyecto guardado.

Usa --require-description-evidence con --artifacts para conservar la respuesta exacta a describe de cada anfitrión en description.json. En la verificación se coteja el hash y se comprueba si la revisión, el destino y las funciones requeridas permiten la edición. Los casos rechazados también conservan la respuesta, incluido el descriptor con estructura inválida.

La comprobación previa lee el JSON de capacidades del anfitrión y la herramienta. Evalúa la operación en la revisión 1 del perfil de edición, aunque ambos anuncien la revisión 2. Usa --runtime-description para comparar con la respuesta describe capturada. El comando abre solo los JSON indicados. El resultado previo es orientativo y el acuerdo al conectar determina si el anfitrión puede pedir la operación.

```sh
python examples/sdk/tools-editing/preflight_editing_profile.py examples/sdk/tools-editing/preflight-host.json examples/sdk/tools-editing/preflight-tool.json --operation edit-note-velocity --target note-selection --host-feature edit-transaction
```

Usa --require-advertised-recheck para conservar una oferta previa compatible y la respuesta describe en los casos sin revisión común. La oferta anuncia la edición de velocidad en la revisión 1 y la herramienta en ejecución solo admite la revisión 2. Ambos anfitriones deben abstenerse de pedir una edición y preservar el archivo y Deshacer. La evidencia guarda advertised-description.json y description.json.

Usa --check-runtime-subset con --runtime-description para comprobar la regla propuesta de restricción. El informe muestra revisiones añadidas, pares de operación y destino nuevos y requisitos retirados. Se rechazan los pares duplicados. requestEligible requiere que el subconjunto sea compatible y que haya un acuerdo vigente para la operación. Retirar la revisión 1 es una restricción válida, pero impide una solicitud del perfil de edición.

Añade --require-advertised-expansion para probar la regla propuesta con ambos anfitriones. La herramienta mantiene la edición de velocidad declarada y añade una edición de escala no anunciada. Los anfitriones devuelven capability-mismatch antes de pedir una propuesta y conservan el proyecto y Deshacer. Un control retira una revisión, conserva la revisión 1 y verifica que la edición de velocidad pueda aplicarse y deshacerse.

Los hosts de referencia leen como máximo 65 537 bytes del archivo de capacidades anunciado. Antes de iniciar la herramienta, rechazan la falta de un campo obligatorio, las declaraciones de más de 64 KiB y los pares de operación y objetivo duplicados. Tras compilar el SDK de TypeScript, se puede ejecutar test_advertised_host_gate.py para comprobar ambos hosts y formatos de proyecto. Una herramienta instrumentada registra toda invocación, incluida la consulta de capacidades.

Una oferta válida debe admitir la operación y el objetivo seleccionados en la revisión 1 y requerir únicamente funciones disponibles en el host. Una oferta incompatible devuelve prelaunch-unavailable y conserva los bytes anunciados sin iniciar la herramienta. El host vuelve a comprobar la compatibilidad en ejecución antes de solicitar una propuesta.

La misma prueba comprueba tres respuestas en ejecución tras una oferta previa compatible. Eliminar una función obligatoria del host o añadir una revisión no anunciada devuelve capability-mismatch. Añadir un requisito que el host no puede cumplir devuelve unavailable. En los tres casos, ambos hosts conservan las dos declaraciones y solo envían describe.

<a id="plan-search-roots-for-the-discovery-draft"></a>
### Preparar rutas de búsqueda para el borrador de detección

[Borrador de descubrimiento e instalación de OSTF Tools](../../../docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)

El ejemplo sin conexión recibe las rutas resueltas por el host y muestra el orden propuesto: primero la ruta del usuario, después las rutas adicionales registradas y, por último, las rutas del sistema. Compara los nombres de las rutas sin acceder al sistema de archivos. La búsqueda de directorios y la deduplicación de alias, como los enlaces simbólicos, corresponden al escaneo.

```sh
python examples/sdk/tools-editing/plan_discovery_roots.py linux --home /home/demo --additional /work/tools
```

En Windows, indique LocalAppData y ProgramData tal como las resuelve el host. En macOS, indique el directorio de inicio del usuario. La prueba test_plan_discovery_roots.py usa datos simulados de los tres sistemas.

<a id="scan-temporary-roots-for-draft-tool-descriptors"></a>
### Buscar descriptores de herramientas en directorios temporales

El esquema describe la estructura de ostf-tool.json para una búsqueda orientada a un destino. El anfitrión comprueba además los bytes JSON originales, el ID y la versión con los nombres de directorio, la unicidad de las claves de operación y de punto de entrada, y la ubicación del ejecutable seleccionado. El ejemplo incluye rutas relativas al paquete para Windows y Linux. [Esquema provisional del descriptor](../../../../../../examples/sdk/tools-editing/ostf-tool.schema.json) · [Ejemplo de descriptor](../../../../../../examples/sdk/tools-editing/ostf-tool.example.json)

Ejecute python examples/sdk/tools-editing/scan_discovery_layout.py ROOT con una o más rutas absolutas en orden de prioridad. El ejemplo enumera los descriptores en toolId/version/ostf-tool.json y comprueba la versión del manifiesto, el ID y la versión del paquete. Informa de las rutas ilegibles y de los descriptores incorrectos sin interrumpir el escaneo. El inventario queda disponible para revisión. La compatibilidad, la elección de versión y el arranque se comprueban en pasos separados.

Ejecute python examples/sdk/tools-editing/test_scan_discovery_layout.py -v para probar la detección con directorios temporales. El caso de enlaces simbólicos requiere que el sistema permita crearlos.

Añada --platform windows --arch x86_64 para inspeccionar las capacidades y el punto de entrada para framed-json-stdio-v1. Si no hay coincidencia, el descriptor permanece en el inventario con un punto de entrada nulo. Una entrada válida debe indicar un archivo regular local dentro del paquete. El escaneo comprueba la ruta con el descriptor y los metadatos del archivo, sin abrir el ejecutable.

<a id="resolve-a-saved-tool-reference"></a>
### Resolver una referencia de herramienta guardada

El esquema de referencia guardada incluye el ID de herramienta y de instancia, la revisión del perfil de edición, las operaciones requeridas y los ajustes opcionales. Elija una versión exacta o un límite inferior inclusivo y superior exclusivo. El anfitrión comprueba el orden del intervalo y la compatibilidad del paquete instalado. Guarde la ruta local seleccionada y la autorización de inicio en la configuración del anfitrión. [Esquema provisional de referencia](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.schema.json) · [Ejemplo de referencia](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.example.json)

El ejemplo del borrador compara la ID, la restricción de versión, el esquema de ajustes y las operaciones requeridas con el inventario estático. Entre los paquetes compatibles, prioriza el primer directorio de búsqueda y luego su versión compatible más alta. Si los paquetes tienen la misma precedencia que la versión seleccionada y su identidad no se ha verificado, informa de un conflicto. El archivo de referencia y sus ajustes se conservan incluso si falta el paquete.

```sh
python examples/sdk/tools-editing/select_discovered_tool.py REFERENCE_JSON examples/sdk/tools-editing/preflight-host.json ROOT --platform windows --arch x86_64 --host-feature edit-transaction
```

El selector devuelve host-feature-unavailable si añadir solo edit-transaction haría apto un paquete instalado. No devuelve ningún candidato para iniciar. Si falta el paquete o la versión es incompatible, devuelve unavailable. La comprobación de inicialización de Python también impide enviar una trama cuando se le pasa un candidato y el anfitrión carece de las capacidades necesarias.

Si la mejor versión compatible aparece en varias raíces, la selección automática usa la raíz prioritaria cuando coinciden la cadena de versión completa y la huella acotada del paquete. Las diferencias de contenido, las cadenas de compilación distintas con igual prioridad o los archivos sin verificar dejan un conflicto pendiente. Tras seleccionar se comprueba la autorización local de inicio.

<a id="check-a-local-approval-before-starting-the-tool"></a>
### Comprobar la aprobación local antes de iniciar la herramienta

Ejecute python examples/sdk/tools-editing/test_discovered_tool_approval.py -v. El prototipo vincula la aprobación local con el ID, la versión y el punto de entrada elegidos, y con un inventario acotado de rutas relativas y resúmenes SHA-256. Si cambia el descriptor se requiere un nuevo escaneo. Si cambian los bytes del ejecutable, de una biblioteca o de los ajustes predeterminados, se requiere una nueva aprobación. La prueba de dos hosts comprueba la identidad antes de iniciar cada proceso.

La referencia del proyecto es portable y el host aporta la aprobación por separado. La autenticación del proveedor y los controles del sistema operativo durante el inicio siguen en borrador.

Los dos anfitriones de referencia usan el mismo comprobador antes de iniciar la herramienta para verificar la restricción de versión guardada y los bytes autorizados del paquete. El anfitrión de Python lo llama directamente. El de JavaScript lo ejecuta con el intérprete local de Python de la prueba. La prueba de tramas confirma que un descriptor modificado requiere una nueva búsqueda, un ejecutable modificado requiere autorización y una versión fuera del intervalo guardado se rechaza.

Use el diagnóstico de inicio del borrador para elegir la acción del anfitrión. host-feature-unavailable indica que el anfitrión no puede confirmar ediciones. reference-incompatible indica que el candidato ya no satisface la referencia guardada. rescan-required indica que el descriptor cambió. approval-required indica que el candidato requiere autorización local. package-unavailable indica que el paquete actual no pudo verificarse. La autorización local registra los bytes inspeccionados. La identidad del editor y la protección del sistema operativo frente a cambios entre la verificación y el inicio son decisiones independientes.

Ejecute python examples/sdk/tools-editing/check_draft_startup_adapter.py con --host-adapter, --host-build y --evidence para comparar un comando externo con el anfitrión de referencia. El adaptador recibe como últimos tres argumentos el proyecto de trabajo, el JSON del caso y el directorio de salida. El caso proporciona una herramienta seleccionada, una referencia guardada y una autorización local. Cada rechazo devuelve connection-failed, un diagnóstico de inicio y undoDepth. El comprobador compara cinco rechazos tanto en Core independiente como en OSTFP y escribe el informe al superarse todos los casos. La ejecución con el adaptador de referencia identifica el ejemplo de prueba y comprueba el verificador. Use los registros de la DAW como evidencia de su comportamiento interno.

La misma prueba del adaptador ejecuta un caso preview-apply exitoso por formato. La herramienta usa la configuración de velocidad guardada para proponer la edición. Devuelva committed-and-undone e incluya la profundidad de deshacer durante la vista previa. Escriba la solicitud, la propuesta, la vista previa, el proyecto sin cambios durante la vista previa, el proyecto guardado y la partitura reabierta en el directorio de salida. El comprobador valida los resultados y verifica que deshacer restauró los bytes originales del proyecto.

Para reproducir la comparación entre lenguajes, especifique su ejecutable de Python en --host-adapter y examples/sdk/tools-editing/host-framed-adapter.py en --adapter-script. El adaptador de Python ejecuta la conexión por tramas de Python y el anfitrión existente del perfil de edición. El comprobador compara sus resultados con los del anfitrión de referencia de JavaScript.

Los adaptadores de referencia que tramitan una propuesta envían `shutdown` cuando la herramienta declara `result.shutdownAcknowledgement: true` durante la inicialización. La herramienta debe confirmar con el mismo identificador de solicitud y `status: "ok"`. Si se omite o vale `false` se usa el fin de la entrada para las herramientas anteriores. Los adaptadores cierran la entrada de la herramienta y exigen que finalice correctamente antes de previsualizar o aplicar la propuesta. Una confirmación ausente o rechazada, un identificador de respuesta inesperado, una propuesta incompleta o una salida con error produce `connection-failed`. El intercambio de cierre y la salida del proceso hijo comparten un plazo de dos segundos. En caso de fallo se conservan los bytes del proyecto, el punto de control SQLite existente y la profundidad de deshacer.

`--require-shutdown` captura y verifica los intercambios de cierre del lado de la herramienta en Core y OSTFP. Con una confirmación válida se comprueba la previsualización, la aplicación, la reapertura y la acción de deshacer. Ante un ID de respuesta incorrecto o un rechazo explícito se comprueban los bytes originales, la ausencia de entradas para deshacer y que no se haya generado una previsualización ni guardado una edición. Si se activa la comprobación de SQLite, también se verifican el punto de control original y el proyecto ajeno. El registro conserva la solicitud recibida y la respuesta preparada por la herramienta. El registro de transacciones de la DAW indica cuándo se aplicó la edición.

Para exigir el sistema de captura registrado al verificar sin conexión, use `--require-capture-platform Windows`, `--require-capture-platform Linux` o `--require-capture-platform Darwin`. El verificador puede ejecutarse en un sistema distinto del que hizo la captura. Los informes anteriores a la incorporación del campo de plataforma se pueden verificar sin esta opción.

Añada --artifacts con un directorio nuevo para conservar las entradas del proyecto, las observaciones del anfitrión, los marcadores de inicio de la herramienta y los resultados junto a --evidence. Para verificarlos sin iniciar un anfitrión ni una herramienta, indique el mismo directorio con --artifacts y el informe con --verify-evidence. El comprobador vuelve a validar los diagnósticos, solicitudes, propuestas, proyectos de vista previa y guardados, partituras reabiertas y la restauración exacta al deshacer. Los recuentos de deshacer proceden de las observaciones del anfitrión.

Para probar el adaptador de referencia de Python con un almacén SQLite local del anfitrión, indique --adapter-arg=--sqlite y --require-sqlite-checkpoint. La prueba comprueba que el archivo exportado coincide con la base de datos después de deshacer y que otro proyecto de la misma base de datos queda intacto. Use --require-sqlite-checkpoint con --verify-evidence para exigir esta comprobación también sin conexión.

Añada --require-conflicts para probar un guardado concurrente antes de aplicar y antes de deshacer. El JSON del caso indica el proyecto concurrente en concurrent o concurrentUndo. Devuelva stale si el conflicto ocurre al aplicar y undo-stale si ocurre al deshacer. La exportación final debe coincidir con el proyecto concurrente y el intento fallido de deshacer conserva su entrada. La verificación sin conexión también comprueba la entrada concurrente conservada y la exportación final.

Añada --require-restart junto con --require-conflicts para iniciar un nuevo proceso anfitrión tras cada conflicto. El proceso usa la misma referencia guardada y autorización local. Con --require-sqlite-checkpoint, el adaptador reabre la base de datos existente indicada por reopenSqlite y comprueba que coincide con la exportación más reciente. El verificador compara la base de datos antes y después del reinicio y comprueba que la revisión avanza con la nueva aplicación y la acción de deshacer, mientras se conservan los bytes del proyecto más reciente.

<a id="verify-a-daw-integration-against-a-recorded-source-revision"></a>
### Verificar la integración con una DAW contra una revisión de código registrada

Separe la búsqueda de la DAW, la conexión de la herramienta y la transacción del proyecto. La búsqueda devuelve el inventario de descriptores y los diagnósticos. La conexión comienza cuando el usuario elige un paquete compatible y el anfitrión confirma la autorización local. La transacción usa la revisión, el guardado y la opción de deshacer de la DAW.

```mermaid
flowchart LR
    A[ostf-tool.json] --> B[toolId / version]
    B --> C[local approval]
    C --> D[initialize]
    D --> E[Editing Profile proposal]
    E --> F[Preview]
    F --> G[Apply / Save / Reopen]
    G --> H[Undo]
```

Al iniciar una integración nueva, ejecute la misma prueba en tres etapas.

1. Use la búsqueda de la DAW para registrar las raíces ordenadas, los diagnósticos y el ID y la versión de la herramienta elegida. Compruebe los candidatos ausentes y en conflicto, y vuelva a intentar una elección explícita después de autorizarla.
2. Registre el acuerdo real de capacidades en ejecución, la solicitud y la propuesta. Mantenga la referencia del proyecto y los ajustes portátiles al reabrir. Guarde la ruta elegida y la autorización en la configuración local del anfitrión.
3. Pruebe la vista previa, la aplicación, la reapertura y la opción de deshacer en el modelo de proyecto de la DAW. Si se produce un guardado concurrente, conserve el proyecto más reciente ante una aplicación o una acción de deshacer obsoletas. Guarde los registros de revisiones y transacciones con los archivos exportados.

<a id="reproduce-the-reference-reports"></a>
### Reproducir los informes de referencia

Ejecute el comando desde la raíz del repositorio después de compilar el SDK de TypeScript. Cada ejecución crea un directorio nuevo y usa el adaptador de referencia de Python para compararlo con el anfitrión de referencia de JavaScript.

```powershell
$repoCommit = (git rev-parse HEAD).Trim()
$python = (Get-Command python).Source
$run = Join-Path 'artifacts' ('ostf-tools-handoff-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $run | Out-Null
$report = Join-Path $run 'report.json'
$exports = Join-Path $run 'exports'
$harness = 'examples/sdk/tools-editing/check_draft_startup_adapter.py'
$checks = @('--require-sqlite-checkpoint', '--require-conflicts', '--require-restart',
  '--require-discovery', '--require-discovery-refusals', '--require-explicit-choice',
  '--require-renewed-approval', '--require-identical-copies', '--require-initialize-trace')
& $python $harness --host-adapter $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py `
  --host-build 'Python SQLite reference adapter (fixture)' --adapter-arg=--sqlite `
  --source-commit $repoCommit --evidence $report --artifacts $exports @checks
if ($LASTEXITCODE) { throw 'Reference adapter run failed' }
& $python $harness --source-commit $repoCommit --verify-evidence $report --artifacts $exports `
  --verify-adapter-executable $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py @checks
if ($LASTEXITCODE) { throw 'Reference evidence verification failed' }
```

Para repetir la verificación en otra máquina, use una copia limpia del commit registrado. Para el informe de una DAW independiente, indique su comando de adaptador y la versión real. Use la comprobación opcional de SQLite solo si el adaptador expone el esquema de puntos de control de referencia. Conserve la huella del adaptador, la versión de la DAW y los registros del anfitrión junto con report.json y exports.

Con `--require-initialize-trace`, la prueba guarda la solicitud y la respuesta de inicialización para los casos principales de edición. La reproducción verifica el ID de solicitud, la oferta del anfitrión, la identidad de la herramienta, la operación acordada, el esquema de configuración y el resumen criptográfico del registro. Los informes anteriores se pueden reproducir sin este requisito.

Pasar `--verify-adapter-executable` o `--adapter-script` durante la verificación sin conexión para comparar el archivo local correspondiente con el SHA-256 del informe. La comprobación lee el archivo sin ejecutarlo. El ejecutable y el script del adaptador se verifican byte por byte antes y después de los casos en vivo. En otra plataforma, estas opciones requieren una copia de los archivos originales. Si omites las opciones, se comprueban los resultados guardados sin comparar los archivos locales del adaptador.

Para usar instalaciones aisladas en ambos hosts de referencia, establece `OSTF_TEST_INSTALLED_NPM` en el directorio del paquete npm instalado y `OSTF_TEST_INSTALLED_PYTHON` en el directorio de instalación del wheel. Mantén esas rutas en el entorno durante la captura y la reproducción. Los hosts de referencia fallan si falta una instalación solicitada.

El informe registra cómo se carga cada SDK de referencia. Si está instalado, incluye el nombre y la versión del paquete y el SHA-256 de la lista y el contenido de los archivos instalados. La huella de npm abarca `package.json` y `dist/`. La huella de Python abarca `ostf_sdk/` sin las cachés de bytecode. Usa `--verify-reference-packages` con el entorno de captura para comparar la identidad durante la verificación sin conexión. Omite la opción para reproducir informes anteriores.

Indique el commit completo de la copia de trabajo con --source-commit al registrar y verificar el informe. El informe incluye huellas del comprobador, el anfitrión de referencia por tramas, el verificador de inicio y la herramienta de prueba. Para calcularlas se normalizan los finales CRLF a LF en estos archivos. CI toma el commit de la copia de trabajo y guarda el informe y los archivos en el artefacto del perfil de edición.

Añada --require-discovery para pasar al adaptador raíces de búsqueda ordenadas y una referencia guardada, sin candidato preseleccionado. Informe en discoverySelection del ID, la versión, la prioridad de la raíz y el número de candidatos. El comprobador espera la versión compatible más alta de la primera raíz apta y valida el inicio, la edición, el guardado, la reapertura y deshacer.

Añada --require-discovery-refusals para comprobar una herramienta ausente y dos compilaciones compatibles de igual prioridad. Estos casos prueban la búsqueda del propio adaptador. Devuelva unavailable o conflict en el diagnóstico e indique el ID de instancia guardado, el resultado y el número de candidatos en discoveryResolution. El comprobador verifica que la referencia guardada y el proyecto se conservan y que el adaptador no registra inicio, resultados ni entradas de deshacer.

Añada --require-explicit-choice junto con --require-discovery-refusals para resolver un conflicto eligiendo un paquete revisado en el anfitrión. preferredDescriptor es un ajuste local y debe identificar un candidato que siga siendo apto. El anfitrión verifica la autorización local antes de iniciarlo. Un candidato preferido incompatible o ausente devuelve selection-unavailable. El proyecto conserva su referencia guardada original.

Añada --require-renewed-approval junto con --require-explicit-choice para modificar el ejecutable seleccionado después de autorizarlo. La autorización anterior debe devolver approval-required, conservar el proyecto y dejar la herramienta sin iniciar. El siguiente intento usa una autorización para el paquete modificado y debe completar la edición y la acción de deshacer con la misma referencia guardada.

Para una prueba en una DAW independiente, ejecute su búsqueda real de descriptores, la autorización y el inicio del proceso. Compruebe el acuerdo de capacidades en ejecución y use las funciones de vista previa, guardado, reapertura y deshacer de la DAW. Conserve la versión exacta y el registro de transacciones de la DAW con el informe. El comando de prueba comprueba la selección declarada y los resultados exportados. Los instaladores del sistema y la identidad del editor requieren pruebas propias.

Pasa --daw-executable y --daw-log juntos para vincular el ejecutable del DAW y el registro de transacciones al informe de arranque. Usa el ejecutable del propio DAW y configura el adaptador para que termine de escribir el registro antes de que finalice la captura. La comprobación compara el ejecutable antes y después de los casos y exige un registro nuevo o modificado con contenido. Durante la reproducción sin conexión, pasa las mismas dos opciones con los archivos conservados. Las huellas identifican los archivos proporcionados. Comprueba las acciones del DAW en el registro de transacciones y en los resultados exportados.

Añada --require-identical-copies para comparar dos instalaciones idénticas con un par en el que solo cambió el paquete de menor prioridad. El par idéntico debe elegir la raíz prioritaria y completar la edición. El par modificado debe devolver conflict y conservar el proyecto, la referencia guardada y la pila de deshacer.

<a id="stage-and-publish-a-tool-in-a-discovery-root"></a>
### Preparar y publicar una herramienta en una raíz de búsqueda

Ejecuta python examples/sdk/tools-editing/test_publish_staged_tool.py -v. El instalador de referencia valida el paquete en un directorio de preparación y vuelve a comprobar su identidad antes de moverlo al directorio de la versión en la misma carpeta de la herramienta. El escaneo omite los paquetes en preparación. Los instaladores que cooperan usan un bloqueo de publicación. Las pruebas cubren cambios de contenido, una ruta ocupada, un bloqueo existente y directorios de preparación de otra raíz. Quedan pendientes la integración con instaladores nativos y la durabilidad ante cortes eléctricos.

Tras interrumpirse la instalación, llama a `inspect_publication` con la raíz original, el ID de la herramienta, la versión, la ruta de preparación, el entorno de destino y la identidad del paquete revisado. `ready-to-publish` indica que la copia preparada coincide y `published` indica una copia instalada que coincide. `conflict` indica que existen ambas rutas o que el paquete restante ha cambiado. `missing` indica que ninguna de las rutas existe. `publication-busy` indica un bloqueo activo o un marcador del protocolo anterior. La comprobación conserva los archivos del paquete y comunica los errores del sistema de archivos y de validación.

Los instaladores mantienen un archivo de bloqueo en una ruta fija y usan un bloqueo del sistema operativo durante cada operación. Tras la salida de un proceso, otro instalador puede comprobar la copia preparada o instalada sin eliminar el archivo. Una prueba sale justo antes y justo después del traslado y verifica la identidad revisada. Otro proceso recibe una negativa mientras el bloqueo está activo. Actualiza todos los instaladores antes de compartir una raíz con acceso de escritura. La versión nueva se detiene si hay un marcador anterior para esa herramienta. Detén los instaladores con el protocolo anterior antes del cambio.

La misma prueba retira una versión instalada y revisada. El instalador usa el bloqueo de publicación, vuelve a comprobar la identidad y mueve el paquete a un directorio oculto dentro de la carpeta de la herramienta. La versión deja de aparecer en la búsqueda y los archivos quedan disponibles para limpiarlos después. Una referencia exacta queda sin resolver y un intervalo compatible puede elegir otra versión. Si falla el traslado, la versión sigue visible y se puede reintentar con la referencia existente.

El instalador de referencia puede restaurar una versión retenida en su raíz original si coincide con el paquete revisado. Utiliza el mismo bloqueo de publicación y exige que la ruta de la versión esté libre. La referencia exacta vuelve a resolverse y la aprobación local coincide con el paquete restaurado. La prueba también cubre contenido modificado, un bloqueo ocupado, una ruta de versión ocupada y otro origen de búsqueda. Las pruebas de entrada y salida estándar usan la herramienta restaurada para aplicar y deshacer una edición en Core y OSTFP.

<a id="initialize-a-tool-over-draft-framed-stdio"></a>
### Inicializar una herramienta con el protocolo stdio en borrador

Compile el SDK de TypeScript antes de ejecutar la prueba de ambos hosts.

Ejecute python examples/sdk/tools-editing/test_draft_stdio.py -v. El host de prueba resuelve una referencia guardada e inicia explícitamente una herramienta Python independiente desde un paquete temporal. Comprueba el ID de respuesta de inicialización, la versión del transporte, la identidad elegida, las capacidades en ejecución y los esquemas de ajustes. La herramienta escribe la cabecera y el cuerpo en fragmentos. También se prueban las tramas inválidas y el límite de tiempo.

Después de inicializar, el host inserta los bytes exactos de la solicitud del SDK y los ajustes guardados en una petición de propuesta de velocidad. El host existente de Editing Profile comprueba cancelar la vista previa, aplicar, reabrir y deshacer tanto en Core independiente como en OSTFP. Una propuesta rechazada o una respuesta con un ID incorrecto conserva el proyecto y el historial de deshacer.

La prueba copia primero la distribución en un directorio temporal y comprueba que la búsqueda no devuelve candidatos. Revisa y publica el paquete, resuelve la referencia guardada y verifica que los bytes seleccionados coinciden con la misma autorización local. Los dos anfitriones inician el ejecutable desde el directorio publicado.

La prueba entrega la misma herramienta localizada y la misma referencia guardada a los hosts de Python y JavaScript. Cada host procesa las tramas de manera independiente e inicia su propio proceso de prueba. Se contrastan los mismos bytes de solicitud y propuesta del SDK, la partitura resultante y los miembros del paquete conservados, así como el proyecto y el historial de deshacer en ambos formatos.

La prueba elimina la instalación temporal original y confirma que la referencia guardada queda sin resolver. Instala el mismo paquete en otra raíz y reanuda la edición con los ajustes guardados y la autorización local anterior. Los dos anfitriones comparan la aplicación, la reapertura y la opción de deshacer para Core independiente y OSTFP.

El anfitrión de referencia de JavaScript vuelve a comprobar edit-transaction antes de iniciar una herramienta recibida como candidato ya seleccionado. La prueba toma el candidato de un anfitrión que puede confirmar ediciones y comprueba que el receptor sin esa capacidad no inicia el proceso ni cambia la partitura o el historial de deshacer.

<a id="preserve-an-unresolved-tool-reference-during-a-project-save"></a>
### Conservar una referencia de herramienta sin resolver al guardar un proyecto

Ejecute python examples/sdk/tools-editing/test_saved_reference_persistence.py -v después de compilar el SDK de TypeScript. La prueba guarda una edición de título en Core independiente y OSTFP, y vuelve a abrir el resultado en otro directorio con el archivo de referencia de prueba. Ambos SDK conservan los bytes de la referencia, incluidos los ajustes y los campos desconocidos, cuando falta la herramienta o no es compatible.

Un documento de metadatos opaco y opcional dentro de un OSTFP también puede contener la referencia de prueba. Los dos lectores de la edición devuelven el documento original. Ambos escritores de títulos de la versión candidata rechazan ese paquete y conservan los bytes originales. El borrador aún requiere adoptar un rol de documento y un contrato de escritura.

<a id="check-a-standalone-score-and-its-companion"></a>
### Comprobar un Score independiente y su documento complementario

Ambos documentos complementarios del borrador usan la misma matriz instances. El documento independiente se vincula al SHA-256 exacto de la partitura. El de OSTFP se vincula al ID de proyecto del Manifest y se lee mediante una declaración de metadatos opcional con su propio resumen del miembro. El anfitrión verifica que los IDs de instancia sean únicos y comprueba el vínculo antes de usar los ajustes. Los ejemplos coinciden con la demo distribuida A path into the chorus. El ejemplo OSTFP es un miembro JSON para el paquete de prueba. [Esquema del documento complementario](../../../../../../examples/sdk/tools-editing/ostf-tool-companion.schema.json) · [Ejemplo independiente](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-standalone.example.json) · [Ejemplo OSTFP](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-ostfp.example.json)

Los verificadores aceptan un campo de asociación para la forma seleccionada. Comparten las comprobaciones del selector para la referencia guardada, incluido el orden del intervalo de versiones, las operaciones requeridas y un valor cuando existen ajustes. Una instancia no válida informa de su posición en la matriz. Los campos desconocidos y valores válidos de los ajustes se conservan intactos.

Ejecute python examples/sdk/tools-editing/check_reference_binding.py SCORE REFERENCE con rutas explícitas. La prueba usa scoreSha256 para vincular las referencias con los bytes exactos del Score independiente. Tras mover o renombrar el par, se mantiene la coincidencia. Si el Score se sustituye o edita, la prueba devuelve score-mismatch y retiene las referencias.

Un escritor de Core independiente tendría que publicar juntos el nuevo Score y la huella actualizada o recuperar el guardado interrumpido antes de adjuntar los ajustes. Para OSTFP se propone un documento opcional reconocido en el Manifest, con su propia suma de contenido y con referencias que se mantengan intactas tras cambios ajenos en el Score. La prueba de metadatos opacos muestra la limitación de escritura que aborda la propuesta. El nombre de archivo y el rol del documento siguen en discusión.

Para comprobar la recuperación en modo de solo lectura, añada --previous OLD_SCORE OLD_REFERENCE y --intended NEW_SCORE NEW_REFERENCE. Ambos pares conservados deben superar la comprobación del hash. Cuando un archivo actual es nuevo y el otro sigue siendo el anterior, el comando indica cuál falta reemplazar. Los bytes inesperados generan un conflicto. Un escritor debe bloquear y volver a comprobar ambos archivos actuales antes de aplicar el plan.

Ejecute python examples/sdk/tools-editing/test_draft_reference_checkpoint.py -v para probar el enfoque de SQLite local al host. El host guarda el Score y su documento complementario en una sola revisión. La prueba vuelve a abrir la base de datos, reintenta por ID de operación un guardado completado, comprueba guardados concurrentes y deshacer desde una revisión obsoleta, y restaura exactamente el par anterior con un deshacer vigente. La publicación de los dos archivos portables desde ese punto de control sigue siendo una decisión del borrador.

Ejecute python examples/sdk/tools-editing/test_draft_reference_export.py -v para probar la publicación en un directorio nuevo del host. El escritor conserva la revisión prevista y ambos resúmenes, completa los archivos que faltan al reintentar y crea una marca de finalización tras verificar los bytes. El lector comprueba la marca y ambos archivos antes de entregar el par. La prueba cubre interrupciones después de cada archivo, la copia de un directorio completo, contenidos en conflicto y cambios del punto de control. La durabilidad ante cortes eléctricos y la publicación en destinos existentes requieren un diseño y pruebas separados.

<a id="bind-the-ostfp-companion-to-the-package"></a>
### Vincular el documento complementario de OSTFP con el paquete

Ejecute python examples/sdk/tools-editing/test_ostfp_reference_binding.py -v. El lector existente verifica el miembro de prueba según el resumen declarado. El lector del borrador compara el projectId del documento con el del Manifest. Así, las ediciones del Score sin relación con la referencia mantienen sus bytes, mientras que un documento copiado a un paquete con otro ID de proyecto queda sin resolver.

La prueba crea paquetes con los Scores original y editado para comprobar la asociación propuesta. Una bifurcación deliberada con un nuevo ID de proyecto requeriría decidir expresamente si conserva los ajustes.

La prueba compara la familia experimental OSTF-Tool-References bajo metadata con un nuevo rol toolReferences. Los lectores de ambas ediciones abren la variante metadata y conservan sus bytes como datos opacos. Ambos rechazan el nuevo rol. El campo required hace que el lector actual marque el documento como obligatorio y no resuelto.

El borrador recomienda metadata opcional con una familia propia. Un futuro escritor podría validar la familia, el ID de proyecto y el resumen del miembro, y conservar el miembro original al editar otras partes del Score. Los escritores de títulos actuales rechazan los paquetes probados y conservan los originales. La familia y el contrato de escritura siguen siendo propuestas.

Los esquemas Manifest de la versión candidata y la disposición pública aceptan la familia experimental con el rol metadata y rechazan el rol nuevo toolReferences. La sintaxis también admite required. El perfil propuesto exigiría required false para conservar los ajustes de herramientas no disponibles.

Para una primera regla de edición de títulos, el escritor exigiría un único documento reconocido con la familia y versión declaradas, el rol opcional metadata, el ID de proyecto correspondiente y el resumen del miembro verificado. Conservaría tanto los bytes como la declaración del documento y actualizaría el resumen del Score editado. Los documentos opacos fuera de ese alcance mantienen la política de escritura existente. El experimento conserva el esquema publicado y el comportamiento del escritor.

| Declaración en Manifest | Lectores actuales de la edición | Editores actuales de título de la versión candidata |
| --- | --- | --- |
| `metadata`, `required: false` | Conservan los bytes del miembro opaco | Rechazan el paquete |
| `metadata`, `required: true` | Conservan los bytes e indican metadatos obligatorios sin resolver | Rechazan el paquete |
| `toolReferences` rol | Rechazan Manifest | Rechazan el paquete |

Ejecute python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --plan-title-write para comprobar las condiciones propuestas. draft-companion-eligible indica la ruta y el resumen del miembro que debe conservarse. El comando solo lee el Score y el ZIP. La presencia de documentos opacos adicionales, referencias duplicadas, metadatos obligatorios, un ID de proyecto distinto o un resumen no válido impide que el paquete sea apto. El editor actual sigue rechazando estos paquetes de prueba.

Ejecute python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --prepare-companion INSTANCES_JSON para preparar un miembro y su declaración de metadatos opcional a partir de una matriz de referencias guardadas. El comando devuelve la cadena exacta memberUtf8, su declaración y sourceSha256 del paquete de entrada. Codifique la cadena del miembro en UTF-8 para comprobar el resumen y mantenga la propuesta vinculada a ese paquete de entrada. Se rechazan documentos de referencia ya declarados, rutas ocupadas e IDs de instancia duplicados. El comando deja intacto el OSTFP.

Ejecute python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-companion PROPOSAL_JSON COMPOSED_OSTFP para comparar el miembro preparado con un paquete compuesto por separado. La comprobación requiere el paquete de entrada exacto, la declaración y los bytes propuestos, y el contenido intacto de los miembros existentes fuera de Manifest. El único cambio en Manifest debe ser añadir esa declaración al final. Ambos paquetes se abren solo para lectura.

Run `python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-title-edit TITLE EDITED_OSTFP` para comparar la edición del paquete con el cambio exacto de título que genera el SDK para un Core independiente. La comprobación exige que solo cambien el valor del título y su resumen en el manifiesto, y verifica que se conserven el documento complementario de Tool y los demás miembros. Ambos paquetes se abren en modo de solo lectura.

El plan y la verificación del título requieren que el documento complementario de Tool sea el único documento del manifiesto. Un proyecto con una Production Session u otro documento complementario reconocido devuelve `additional-companion-document` en el plan y queda fuera de la verificación del título. Los demás documentos opacos conservan `additional-opaque-document` como diagnóstico. Las pruebas de referencia también comprueban que los dos módulos actuales del SDK para editar títulos rechazan el archivo de prueba con el documento complementario de Tool mediante `SDK.UNSUPPORTED_FORMAT`.

<a id="check-the-adapter-command-with-the-reference-host"></a>
### Comprobar el comando del adaptador con el host de referencia

Usa el host de referencia Node.js para comprobar la invocación del adaptador y la escritura del informe. Esta prueba usa módulos de prueba y registra la compilación del host de referencia. Usa un nombre nuevo para el informe en cada ejecución.

```powershell
$NodeHost = (Get-Command node).Source
$ReferenceHost = (Resolve-Path examples/sdk/tools-editing/host.mjs).Path
python examples/sdk/tools-editing/check.py `
  --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-arg $ReferenceHost --host-build "Node.js reference host (fixture)" `
  --evidence artifacts/daw-tools-reference-evidence.json --artifacts artifacts/daw-tools-reference-artifacts
```

<a id="verify-project-wide-reopening-from-an-external-host"></a>
### Verificar la reapertura del proyecto en un anfitrión externo

Use un proyecto desechable con dos instancias de plug-in editables. Guarde una edición válida en la primera instancia y, antes de entregar su respuesta, guarde un punto de control más reciente con un tercer valor. Permita que se complete la restauración nativa. Capture las llamadas MCP y exporte el OSTFP ganador tras cada fase.

| Fase | Llamadas MCP en orden |
| --- | --- |
| Bloqueado | Anfitrión bloqueado: read_catalog (primero), apply_change (primero), read_change_receipt (primero), read_catalog (primero), read_catalog (otro), preview_change (otro), apply_change (otro). |
| Reabierto | Anfitrión nuevo: read_catalog (primero), read_change_receipt (primero), undo_change (primero), read_catalog (otro). Use el ID de la primera aplicación para ambas consultas de recibo y para la reversión tras reabrir. |

Use kind ostf-tools-mcp-reopen-gate y version 1 en trace.json. Registre hostBuild, el mapa deviceBindings de ID de instancia a channelId y deviceId y las observaciones blocked y reopened. Cada observación incluye calls con tool, arguments y reply, además de ostfp con sha256 y byteLength. Use structuredContent de MCP como reply y omita ostf_ del nombre de la herramienta.

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp
```

El verificador comprueba ambos dispositivos, sus estados vinculados y el OSTFP ganador exacto. La traza recoge las respuestas observadas del anfitrión. Para demostrar la carrera de guardado y el audio en un DAW, adjunte sus mediciones de transacciones y audio.

La referencia de Windows escribe una traza de ejemplo y ambos OSTFP por modo de diario SQLite cuando se indica --reopen-evidence DIRECTORY a check_parameter_mcp_saved.py.

<a id="verify-recovery-after-the-host-closes-the-session"></a>
### Verificar la recuperación tras cerrar la sesión

Use la misma carrera entre dos dispositivos y haga que falle la restauración nativa para que el anfitrión cierre la sesión. Mantenga los campos de la traza y use kind ostf-tools-mcp-closed-session. Registre las llamadas de la sesión cerrada en blocked y use la misma observación reopened y el mismo verificador de arriba.

En la conexión anterior, lea ambos catálogos en orden y aplique al primer dispositivo. Consulte el recibo, enumere las instancias y vuelva a leer los catálogos en el mismo orden. Después, solicite vista previa y aplicación en el otro dispositivo y reversión en el primero con su última revisión publicada y un ID de solicitud nuevo.

El verificador exige una lista vacía, catálogos nulos y respuestas denegadas para consulta de recibo, vista previa, aplicación y reversión tras el cierre. En la nueva conexión comprueba la identidad nueva del proyecto, las identidades estables de los dispositivos, el último valor y la coincidencia de los OSTFP exportados. La referencia guarda el ejemplo de cierre en closed/ dentro del directorio de cada modo de diario.

Si la edición interrumpida nunca se confirma y no hay otro guardado, use kind ostf-tools-mcp-interrupted-save y el orden de llamadas de sesión cerrada. Exporte el punto de control previo como original.ostfp y registre su identidad en originalOstfp. Ejecute el verificador con --original-ostfp original.ostfp. Comprueba los tres archivos y exige que el parámetro reabierto conserve el valor previo. La referencia guarda estas pruebas en interrupted/ para cada modo de diario.

<a id="verify-a-fresh-apply-and-undo-after-reopening"></a>
### Verificar una aplicación nueva y su reversión tras reabrir

En la nueva sesión cree una propuesta válida desde el catálogo reabierto. Registre la aplicación, la consulta del recibo, ambos catálogos, la reversión, la consulta del recibo y ambos catálogos, leyendo primero la instancia editada. Ponga esas llamadas en retry y anote las identidades de los archivos en appliedOstfp y undoneOstfp. El verificador confirma que la aplicación cambió el estado guardado del dispositivo objetivo y conservó el otro, y que la reversión restauró byte por byte el OSTFP reabierto.

Si la traza contiene retry, indique --retry-ostfp applied.ostfp undone.ostfp. La referencia de Windows exporta esta extensión en interrupted/ junto con original.ostfp.

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp --original-ostfp original.ostfp --retry-ostfp applied.ostfp undone.ostfp
```

La prueba de reintento mantiene las rutas de miembros OSTFP y la vinculación del estado objetivo. La aplicación puede actualizar el miembro de estado objetivo, el manifiesto y la sesión de producción. El verificador compara los bytes originales del resto, incluido el Score y el audio grabado.

Dentro del manifiesto y de la sesión de producción, el verificador de reintento permite actualizar solo el resumen y la longitud del estado objetivo y el resumen resultante de la sesión de producción en el manifiesto. Pueden variar los espacios y el orden de claves de JSON. Se conservan los ajustes de canal, las vinculaciones y los demás valores.

<a id="verify-project-sync-in-the-same-daw"></a>
### Verificar Project Sync en el mismo DAW

Abre dos instancias del mismo Tool VST3. El verificador entrega al adaptador un OSTFP con audio y un caso con `mode: "project-sync"`, las rutas del cargador y del módulo nativos y la selección para editar la velocidad. El adaptador utiliza los controles del DAW y escribe `project-sync.json`, `saved.ostfp` y `reopened.ostfp` en el directorio de salida indicado.

```powershell
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-evidence.json
```

Añade `--artifacts artifacts/daw-project-sync-exports` al comando de ejecución para conservar la traza exacta y los dos archivos OSTFP en un directorio nuevo. Para verificarlos de nuevo sin iniciar la DAW, indica ese directorio y el informe original. El comprobador coteja los tres SHA-256 y la traza del informe con `project-sync.json`, y repite las comprobaciones de Project Sync y OSTFP.

El verificador compara con exactitud los valores decimales del Score, la sesión de producción y el Manifest guardados. Acepta distintas representaciones del mismo valor, como 128.5 y 128.5000. En esta prueba, que cambia la velocidad, incluso una pequeña variación de tempo se considera una edición inesperada.

La traza y el informe requieren JSON inequívoco. Una clave duplicada o un número alterado durante la decodificación hacen que se rechacen. La posición cero de una nota observada puede escribirse como 0 o 0.0. Un valor booleano no supera la comparación.

```powershell
python examples/sdk/tools-editing/check_project_sync.py --verify-evidence artifacts/daw-project-sync-evidence.json --artifacts artifacts/daw-project-sync-exports
```

El DAW también puede escribir la traza y los puntos de control desde su propio ejecutor de pruebas y enviar ese directorio al importador sin conexión. Esta ruta usa las mismas pruebas y genera un informe con `captureMode: "imported-exports"`. El operador indica la compilación del DAW. El informe identifica los bytes verificados de la exportación.

```powershell
python examples/sdk/tools-editing/check_project_sync.py --from-exports --artifacts artifacts/daw-project-sync-exports `
  --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-imported.json `
  --require-storage-revisions --require-native-wire
```

Para identificar el ejecutable del DAW y su registro de transacciones en el mismo informe, añada `--host-evidence HOST_EXECUTABLE TRANSACTION_LOG` al capturar o importar. Indique los mismos archivos con esa opción en la verificación sin conexión para comprobar sus hashes. Conserve el registro de la ejecución del DAW y sus transacciones junto con los archivos exportados.

El adaptador en ejecución debe crear o actualizar un registro de transacciones no vacío antes de salir. La importación admite un registro no vacío conservado y guarda su identidad con las exportaciones. Compare las operaciones de la DAW registradas con la traza y el proyecto guardado.

Añade --require-host-transactions con --host-evidence para verificar el contenido del registro estructurado del DAW al capturar, importar o reproducir. El formato es la versión 1 de OSTF-Tools-Project-Sync-Host-Transactions. El JSON contiene format, version, hostBuild y events. Usa el mismo nombre de compilación que en --host-build. El límite del registro es 65.536 bytes y requiere la traza Project Sync versión 5.

Registra los ocho eventos en el orden de la tabla. Cada evento contiene stage y el entero projectRevision del DAW. Añade proposalId y outcome a edit, stale, denied y retired. Para los eventos posteriores a edit, indica el nombre de archivo en export, la revisión de almacenamiento en storageRevision y el hash de la exportación en sha256.

| Stage | Exportación del punto de control |
| --- | --- |
| `edit` | — |
| `save` | `saved.ostfp` |
| `undo` | `undone.ostfp` |
| `stale` | `stale.ostfp` |
| `denied` | `denied.ostfp` |
| `redo` | `redone.ostfp` |
| `reopen` | `reopened.ostfp` |
| `retired` | `retired.ostfp` |

Recoge los eventos a través de las rutas de edición y almacenamiento del propio DAW. La auditoría coteja el registro con la traza del adaptador y las exportaciones verificadas. Conserva el registro y el ejecutable originales con el informe para comprobar hostTransactionAudit sin conexión.

En la captura en vivo con auditoría, el caso incluye hostTransactions con path y hostBuild. El adaptador debe escribir el registro en esa ruta antes de terminar. El adaptador de referencia registra la edición y los puntos de control guardados en el proceso de edición, y en otro proceso registra la reapertura y el rechazo de la suscripción retirada. Usa una ruta nueva para el registro, que se crea de forma exclusiva.

Para probar la misma verificación con el host de referencia del SDK, usa `project-sync-evidence-host.mjs`. El VST3 nativo genera la propuesta de edición. Dos clientes del SDK leen las vistas autorizadas y SQLite proporciona el OSTFP guardado y reabierto. Usa el cargador nativo y el VST3 de prueba del perfil de edición compilados con las instrucciones anteriores.

El adaptador edita y guarda en un proceso de Node.js. Cuando ese proceso termina, otro lee el punto de guardado de SQLite, crea suscripciones nuevas para las vistas de notas y alturas y exporta el OSTFP reabierto. El adaptador de referencia comprueba que ambos archivos OSTFP coincidan byte por byte.

Para la prueba de referencia, asigna a OSTF_TEST_INSTALLED_NPM el directorio del paquete npm aislado y a OSTF_TEST_INSTALLED_PYTHON el directorio de instalación del wheel. El adaptador Node y sus procesos auxiliares usan el SDK de JavaScript instalado, y la comprobación usa el SDK de Python instalado. El informe registra las huellas de los paquetes configurados, incluido el almacenamiento SQLite de npm. Usa --verify-reference-packages con las mismas instalaciones durante la reproducción para verificar las huellas registradas.

```powershell
$NodeHost = (Get-Command node).Source
$SyncHost = (Resolve-Path examples/sdk/tools-editing/project-sync-evidence-host.mjs).Path
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-script $SyncHost --host-build 'SDK reference with native VST3 proposal' `
  --evidence artifacts/reference-project-sync.json --artifacts artifacts/reference-project-sync-exports
```

Para ejecutar la referencia con el registro estructurado, agrega estas opciones al comando.

```powershell
--host-evidence $NodeHost artifacts/reference-project-sync-transactions.json --require-host-transactions --require-native-wire
```

Uso `--adapter-script` cuando un intérprete ejecuta el adaptador. El informe registra el script por separado del ejecutable. Durante la verificación sin conexión, `--verify-adapter-executable`, `--adapter-script` y `--verify-native LOADER MODULE` comparan los archivos locales con sus hashes registrados sin ejecutarlos. La ejecución comprueba los mismos archivos de nuevo antes de publicar el informe. Los informes archivados se pueden verificar omitiendo estas opciones.

El trabajo de Windows tools-vst3-project-sync compila el VST3 de prueba de Editing Profile y conserva el informe, la traza y los siete archivos OSTFP verificados como windows-project-sync-evidence. El trabajo de Linux tools-checkpoint-evidence vuelve a ejecutar el verificador sin conexión con la verificación de revisiones almacenadas activada.

Use --require-history en la captura y en la verificación sin conexión para exigir un registro de la versión 2. Añade undone.ostfp, denied.ostfp y redone.ostfp. Guarde y exporte después de Undo y Redo. Tras rechazar la edición, exporte el punto de guardado de Undo sin volver a guardar. El verificador comprueba la velocidad original tras Undo, el archivo idéntico después del rechazo y la velocidad editada después de Redo y de volver a abrir.

Use --require-stale en la captura y en la verificación sin conexión para el registro de versión 3, que incluye las comprobaciones del historial. Después de Undo, envíe la propuesta original desde la revisión 1 con el editor autorizado y un ID nuevo. Registre stale-revision y exporte stale.ostfp sin guardar otra vez. El verificador exige que no haya avisos ni lecturas en esa etapa y compara stale.ostfp y undone.ostfp byte por byte.

Use --require-reopen-isolation durante la captura en vivo y la verificación sin conexión de la traza de versión 4. Cuando el anfitrión vuelva a abrir el proyecto en la revisión 1, envíe una propuesta nueva para cambiar la velocidad guardada de 90 a 80, con la suscripción del editor anterior y la revisión 1 de la sesión nueva. Registre la etapa retired con el resultado stale-subscription. Exporte retired.ostfp desde el punto de guardado existente sin volver a guardar. El verificador exige que no haya nuevas notificaciones ni lecturas y compara retired.ostfp y reopened.ostfp byte por byte.

Use --require-storage-revisions en la captura en vivo y la verificación sin conexión de la traza de versión 5. En el objeto checkpoints, use el nombre de cada archivo OSTFP exportado como clave y registre su revision y sha256 al leer los datos guardados que se exportan. El valor revision es una cadena opaca de 1 a 256 caracteres sin espacios al principio o al final. Use un valor nuevo para cada guardado correcto, incluso si coinciden los bytes. El guardado inicial y los guardados posteriores a Deshacer y Rehacer requieren revisiones distintas. Las exportaciones stale y denied conservan la revisión de Deshacer. Al volver a abrir, se conservan la revisión de Rehacer y los bytes exactos. La propuesta de la suscripción retirada conserva la revisión de la reapertura. El verificador compara los valores por igualdad, así que el anfitrión puede usar su propio esquema de revisión.

La captura y la verificación en CI pasan el SHA completo de Git con `--source-commit`. La verificación sin conexión coteja el commit registrado y el SHA-256 del propio verificador, además de los archivos exportados. Para verificar informes anteriores, omite la opción.

Pasar `--require-native-wire` al capturar y verificar para exigir los JSON originales del descriptor, la solicitud y la propuesta VST3. La herramienta negocia el descriptor registrado, compara la solicitud con las notas de prueba y comprueba que la respuesta coincida con la edición confirmada. Conserve esos archivos junto a los OSTFP exportados. La verificación sin conexión comprueba la evidencia guardada sin iniciar el anfitrión.

Para un Tool con estado, indique `--vst3-state CLASS_ID FILE` para restaurar el estado del componente durante la captura y verificar su identidad durante la repetición. Use `--single-note` durante la captura si el Tool aplica el ajuste a todas las notas seleccionadas. La nota vecina queda sin seleccionar como control.

Usa los mismos argumentos finales que en el verificador de edición, incluidas las opciones `--adapter-arg` cuando correspondan. Exporta `saved.ostfp` al guardar y `reopened.ostfp` después de volver a abrir el proyecto en el DAW. El verificador comprueba el Score, el WAV vinculado y los resúmenes del Manifest y de Production Session.

| Etapa | Revisión | Observaciones |
|---|---|---|
| `open` | 1 | Ambas instancias leen velocidad 100 mediante suscripciones distintas. |
| `edit` | 2 | Aplica la propuesta con el permiso de edición. Ambas reciben un aviso y leen velocidad 90. |
| `narrow` | 2 | Limita la suscripción del observador a la altura. Lee la nota MIDI 77. |
| `late` | 2 | Reenvía el aviso y la respuesta de la suscripción anterior. Las suscripciones vigentes no reaccionan. |
| `save` | 2 | Exporta el proyecto guardado. Ninguna instancia recibe un aviso ni vuelve a leer. |
| `undo` | 3 | Ambas reciben un aviso. El editor lee velocidad 100 y el observador, altura 77. |
| `denied` | 3 | Envía una propuesta con un ID nuevo y el permiso limitado a la altura. Las suscripciones no reaccionan. |
| `redo` | 4 | Ambas reciben un aviso. El editor lee velocidad 90 y el observador, altura 77. |
| `reopen` | 1 | Vuelve a abrir el proyecto guardado y lee ambas vistas con nuevas suscripciones. |

Inicia la traza con `{"traceVersion":1,"stages":[...]}`. Registra en cada etapa `stage`, `revision`, `subscriptions` con los ID de `editor` y `observer`, y las listas `notices` y `reads`. Cada aviso incluye `subscriptionId` y `projectRevision`. Cada lectura añade `minimumRevision` y una `view` que contiene `{"notes":[...]}` con la nota seleccionada del Score o `{"pitch":77}`. Registra la primera captura como lectura de la revisión de esa etapa. Si no hubo actividad, deja las listas vacías. En `late`, `replayed.notice` y `replayed.reply` incluyen el ID retirado y su revisión. La respuesta también lleva la `view` original. En `edit` y `denied`, `attempt` incluye el `subscriptionId` del solicitante, un `proposalId`, la `proposal` devuelta y el `outcome` observado (`committed` o `not-authorized`).

El verificador conserva la traza y las huellas de las exportaciones, el módulo de prueba, el verificador, el adaptador, el cargador y el Tool. Para demostrar el funcionamiento en un DAW externo, ejecuta la prueba en el DAW y conserva sus registros originales junto con el informe del perfil de edición.

Las dos exportaciones también deben abrirse con el lector de la edición del SDK. El lector comprueba la disposición ZIP de OSTFP y las vinculaciones entre documentos tanto durante la captura como en la verificación sin conexión. La prueba limita cada exportación a un millón de bytes, tanto comprimida como expandida, y a 64 entradas.

El verificador interrumpe la lectura de un OSTFP en cuanto supera el límite de tamaño del archivo. Compara los miembros solo después de que el SDK haya validado el paquete dentro del límite de tamaño expandido. Un recurso de reemplazo con resúmenes actualizados se rechaza si sus bytes difieren de los del archivo de prueba.

[OSTF herramientas para editar perfiles](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
<a id="inspect-a-mixed-format-project-inventory"></a>
### Inspeccionar un inventario con varios formatos

Ejecuta python examples/sdk/tools-editing/test_global_mix_inventory.py -v. La referencia Python reúne pistas, posiciones de plug-ins, rutas y catálogos autorizados en una captura. La prueba contiene pistas de instrumento, audio, retorno, bus y máster, identidades VST3, CLAP y AU, rutas paralelas y un ciclo. La vista restringida oculta pistas, dispositivos y rutas sin permiso. Un catálogo incoherente impide devolver la vista. La prueba proporciona datos de anfitrión sin cargar plug-ins nativos.

El método opcional read-global-plugin-inventory no recibe argumentos. El anfitrión lo anuncia al ofrecer la captura del diseño y autorizar el inventario para la conexión. Devuelve el inventario autorizado de una revisión o un estado de denegación o captura no disponible. La prueba con subproceso lee el inventario antes y después de aplicar un cambio y tras Deshacer. Coteja el catálogo con la lectura directa y verifica que el otro dispositivo conserva su valor.

El descriptor anuncia un JSON Schema autocontenido para la respuesta del inventario con el catálogo de una instancia. La coincidencia de revisiones y la vinculación de catálogos requieren validación semántica. Ejecuta el verificador del canal con --require-global-inventory y la prueba --serve-native-inventory para validar el esquema y comparar catálogos VST3 y CLAP antes y después de aplicar y deshacer. El anfitrión aporta pistas de audio, instrumento, retorno, bus y máster. Los adaptadores nativos aportan los valores de los dispositivos.

El adaptador MCP opcional ofrece la misma captura mediante la herramienta de solo lectura ostf_read_global_plugin_inventory. Se invoca con un objeto de argumentos vacío. Anuncia el mismo esquema de salida que el canal de parámetros y requiere una conexión autorizada por el anfitrión. La prueba nativa compara los catálogos antes y después de aplicar y deshacer, y comprueba que una conexión restringida no vea las pistas ni rutas ocultas.

Las pistas del inventario pueden incluir trackRole con un ID y la fuente user, host o score. El anfitrión proporciona el rol declarado de toda la pista cuando está disponible. Los roles que cambian con el tiempo se mantienen en Score. La pista también puede declarar puertos de entrada y salida de audio o MIDI, con un número de canales de audio opcional. Cada conexión puede indicar los puertos de uno o ambos extremos. El puerto debe pertenecer a la pista indicada y tener la dirección correcta. Si se indican ambos extremos, deben usar el mismo medio. Los roles y puertos sin especificar se omiten de la respuesta.

Cada plug-in visible puede incluir metadatos con su fuente y los datos disponibles de fabricante, producto y versión. Usa el ID de la instancia cargada para las operaciones posteriores. stateCapabilities indica si el adaptador puede capturar o restaurar el estado opaco. Cada indicador es opcional y false denota una falta de soporte confirmada. El inventario no expone los bytes ni otorga permisos para operar sobre ellos. La prueba nativa confirma la captura y la restauración antes de anunciar las capacidades. Los nombres de producto proceden de la configuración del anfitrión de referencia.

El grafo puede enumerar externalEndpoints autorizados, como entradas de micrófono, salidas de monitor o conexiones MIDI. El anfitrión aporta identificadores opacos válidos en el proyecto y concede visibilidad de los extremos por separado de las pistas. Una conexión puede usar sourceExternalEndpointId para una entrada o destinationExternalEndpointId para una salida. Al menos un extremo debe ser una pista. Para mostrar una ruta, se necesita permiso en ambos extremos. La pista puede indicar un puerto y el anfitrión comprueba que coincidan los medios cuando ambos se especifican. Sin permiso para extremos externos, la respuesta conserva la forma anterior.

<a id="preview-a-global-mix-batch"></a>
### Previsualizar un lote de Global Mix

Envía una propuesta como texto a preview-global-mix-batch por el canal de parámetros o a ostf_preview_global_mix_batch por MCP. El permiso de inventario habilita el método de solo lectura y el descriptor publica el esquema de respuesta. El ejemplo revisa dos EQ en pistas distintas y verifica que la revisión y el historial de Deshacer se mantienen. En la prueba MCP nativa, el destino VST3 con escritura supera la comprobación y el CLAP de solo lectura hace que se rechace el lote. Ambos dispositivos conservan sus valores.

<a id="apply-and-undo-a-global-mix-batch-in-the-reference-host"></a>
### Aplicar y deshacer un lote de Global Mix en el anfitrión de referencia

Ejecuta python examples/sdk/tools-editing/test_global_mix_transaction.py -v. El anfitrión de referencia habilita los lotes con adaptadores síncronos capaces de capturar y restaurar el estado exacto. Tras la confirmación vuelve a validar la propuesta, aplica las modificaciones, verifica la lectura y publica una sola revisión. El cliente que inició la operación puede confirmar un único Deshacer mientras la revisión y el estado posterior coincidan.

Un fallo de escritura o de verificación posterior restaura el estado de los dispositivos que se intentaron modificar. Si la restauración es incompleta, se identifican las instancias afectadas y se cierra la sesión. Las pruebas nativas de Windows verifican Apply y un único Undo en VST3 y CLAP comparando los bytes con el estado original. La persistencia en disco y el procesamiento en tiempo real quedan pendientes.

Si un dispositivo no puede entregar una instantánea de bytes, Apply, Undo y la recarga del punto de restauración devuelven device-state-unavailable antes de escribir. Undo comprueba los bytes restaurados de todos los dispositivos participantes antes de publicar una revisión. Tras un fallo, el host vuelve a comprobar todos los estados capturados. Si persisten diferencias tras revertir, devuelve rollback-incomplete y cierra la sesión de edición.

El cliente de referencia acepta un ID en Aplicar y Deshacer y permite recuperar el resultado confirmado en la misma conexión abierta. Un reintento de Aplicar debe usar los mismos bytes de la propuesta. Un reintento de Deshacer debe indicar la misma revisión esperada. Reutilizar el ID con otro contenido u operación produce un conflicto. El anfitrión revalida los permisos antes de mostrar un resultado. Se puede consultar el resultado confirmado mientras Project Sync está pendiente. Una operación revertida carece de resultado confirmado y puede reintentarse.

Cuando el host de referencia habilita las transacciones por lotes y concede acceso al inventario, el canal y MCP anuncian Apply, Undo y la consulta de resultados con esquemas JSON. Apply recibe la propuesta como texto y requestId. Undo recibe projectRevision del Apply confirmado y su propio requestId. La consulta solo recibe requestId y no requiere confirmación. El host confirma cada cambio y vuelve a comprobar los permisos antes de aplicarlo. Con las dependencias opcionales de MCP, ejecuta python examples/sdk/tools-editing/check_global_mix_batch_transport.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para reproducir el intercambio desde otro proceso.

| Operation | Canal de parámetros | MCP |
| --- | --- | --- |
| Apply | apply-global-mix-batch | ostf_apply_global_mix_batch |
| Undo | undo-global-mix-batch | ostf_undo_global_mix_batch |
| Receipt | read-global-mix-batch-receipt | ostf_read_global_mix_batch_receipt |

Ejecuta python examples/sdk/tools-editing/check_global_mix_batch_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para probar el guardado de OSTFP con SQLite en los modos DELETE y WAL. La primera prueba verifica la reapertura de ambos dispositivos y la restauración del archivo original desde otro proceso. La segunda usa el host por lotes con guardado habilitado y guarda ambos estados antes de publicar la revisión activa y el recibo. Apply y Undo recuperan una respuesta perdida mediante el recibo de SQLite. Un fallo previo a la confirmación restaura los dos estados nativos. Si el guardado es incierto, el host cierra la sesión para poder reabrir el archivo persistente. Esta configuración por lotes no admite escrituras individuales.

Añade la opción --saved a check_global_mix_batch_transport.py para probar las mismas operaciones por el canal y MCP con un host que guarda OSTFP. Otra conexión SQLite publica un OSTFP más reciente y el guardado condicional del lote siguiente falla. El host restaura los dos dispositivos al estado activo anterior y devuelve rolled-back con causa save-stale. Se conserva el archivo y la revisión ganadora. La recarga de ese archivo es una operación aparte.

En la ruta de control de confianza del host, reconcile_saved_checkpoint vuelve a cargar el sucesor inmediato guardado y descarta el Undo del lote anterior. El host verifica los dos estados restaurados y vuelve a comprobar la identidad del punto guardado antes de avanzar la revisión activa. Si falla una restauración, revierte los cambios intentados. Si la reversión es incompleta, cierra la sesión. Una recarga correcta publica una revisión de Project Sync. Si la publicación queda pendiente, el host la reintenta mediante flush_project_sync antes de aceptar otra edición. La prueba de guardado lo verifica con dos lectores de Project Sync con ámbitos separados.

Ejecuta python examples/sdk/tools-editing/check_global_mix_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para cancelar Apply y Undo guardados desde un cliente MCP independiente. La cancelación anterior a la confirmación en SQLite restaura ambos dispositivos y conserva el archivo previo sin recibo. Tras la confirmación, el archivo nuevo sigue activo y la conexión original puede consultar el recibo o reintentar sin otra escritura.

Usa SavedGlobalMix.reopen antes de publicar catálogos o suscribirte a Project Sync. Asigna a ReferencePluginSession un nuevo ID de instancia de proyecto y conserva el espacio de nombres de SQLite. Los estados nativos se deben restaurar del mismo punto guardado antes de abrir la sesión. Ejecuta python examples/sdk/tools-editing/check_global_mix_batch_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para verificar que un nuevo host MCP restaura los estados, crea suscripciones nuevas y rechaza las propuestas de la sesión anterior. Los recibos por lotes y Undo pertenecen a la sesión activa. El nuevo Apply y Undo usan el archivo guardado.

<a id="read-an-effect-chain"></a>
### Leer una cadena de efectos

Llama a read-effect-chain en el canal o a ostf_read_effect_chain en MCP con el trackId y projectRevision del inventario. La respuesta enumera en orden los efectos autorizados, junto con su ID de instancia, ID de complemento y estado de bypass. Una lista effects vacía significa que esta conexión no puede ver ningún efecto. Las pistas ocultas e inexistentes devuelven denied. Una revisión incorrecta para una pista visible devuelve stale. supportedOperations indica las ediciones de cadena disponibles para esta conexión. Actualmente la lista está vacía en el host de referencia.

<a id="preview-an-effect-chain-reorder"></a>
### Previsualizar un cambio de orden de efectos

Envía la propuesta como texto JSON a preview-effect-chain en el canal o a ostf_preview_effect_chain en MCP. El borrador usa la revisión 1, la operación reorder-effect-chain y el destino effect-chain. En input se indican projectId, projectRevision, trackId y los identificadores de instancia de before y after. Ambas listas contienen los mismos efectos sin repetir. El host compara todo el orden actual y devuelve checked o unchanged. Devuelve denied si la conexión no puede leer todos los efectos de la pista. Una previsualización correcta conserva la cadena activa y su revisión.

Una ReferencePluginSession en proceso puede proporcionar replace_effect_layout para modificar la disposición completa capturada en la ruta de control serializada. El adaptador devuelve True al confirmar la disposición deseada o False si falla la comparación sin escribir. El cliente necesita la autorización de pista allows_effect_reorder y la confirmación del host para apply_effect_chain y undo_effect_chain. El host comprueba toda la lectura posterior, restaura la disposición anterior ante discrepancias y cierra la sesión si no logra restaurarla. Apply y Undo publican una revisión cada uno. La prueba verifica una disposición en memoria.

Usa apply-effect-chain, undo-effect-chain y read-effect-chain-receipt en el canal. En MCP usa ostf_apply_effect_chain, ostf_undo_effect_chain y ostf_read_effect_chain_receipt. Comprueba reorder en supportedOperations de la pista. Apply recibe proposal y requestId. Undo recibe el projectRevision de la edición confirmada y un requestId nuevo. Para consultar el recibo, usa requestId. Al reintentar conserva los bytes de la propuesta o la revisión de Undo y el mismo ID de solicitud. Con las dependencias opcionales de MCP, ejecuta python examples/sdk/tools-editing/check_effect_chain_mcp.py para probar un cliente externo.

<a id="save-the-new-order-in-ostfp"></a>
### Guardar el nuevo orden en OSTFP

Ejecuta python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE. La referencia vincula las instancias de efectos de una pista a los ID de dispositivos guardados de un canal de Production. Cambia deviceIds y actualiza el resumen de Production en el Manifest. Conserva los estados nativos, el ruteo, el score y el WAV. Undo escribe el archivo anterior exacto. Un guardado concurrente de SQLite prevalece sobre un Apply de una revisión anterior. La prueba verifica el orden guardado y los bytes. El procesamiento de audio en el nuevo orden se integra por separado.

Para los cambios guardados, pasa el adaptador como commit_effect_layout para que compruebe la autorización y la cancelación después de preparar el archivo y antes de escribir en SQLite. Ejecuta python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para cancelar Apply y Undo desde otro cliente MCP. Antes de confirmar, se conservan el archivo y el orden activo de la revisión anterior. Después, la conexión original puede recuperar el recibo o reintentar sin volver a escribir.

Usa SavedEffectLayout.reopen para restaurar el orden de efectos guardado y los estados nativos vinculados antes de abrir una nueva sesión. Conserva el espacio de nombres de almacenamiento y elige un ID nuevo para la instancia del proyecto. Ejecuta python examples/sdk/tools-editing/check_saved_effect_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para probar dos hosts MCP. La nueva conexión puede aplicar y deshacer un cambio de orden tras restaurar la cadena. La propuesta antigua apunta a la instancia cerrada y su recibo y Undo pertenecen a la conexión anterior.

<a id="preview-inserting-a-host-offered-effect"></a>
### Previsualizar la inserción de un efecto ofrecido por el host

El host habilitado proporciona capture_effect_insert_candidates. El cliente recibe el permiso allows_effect_insert para la pista y la identidad del complemento. Llama a list-effect-insert-candidates por el canal o a ostf_list_effect_insert_candidates por MCP con trackId y projectRevision. La respuesta incluye catalogRevision y el formato, ID de complemento y nombre visible de cada efecto autorizado.

Envía una propuesta de revisión 1 con operación insert-effect y destino effect-chain a preview-effect-insert u ostf_preview_effect_insert. Su entrada incluye projectId, projectRevision, catalogRevision, trackId, la lista completa before de instancias de efectos existentes y plugin con format y pluginId. afterInstanceId es el ID de un efecto existente, o null para la primera ranura de efecto. La respuesta checked indica el índice de inserción entre los efectos. La previsualización remota conserva la cadena.

<a id="apply-an-insertion-inside-the-reference-host"></a>
### Aplicar una inserción en el host de referencia

Proporciona a stage_effect_insert una factoría de confianza para el elemento del catálogo y una función para escribir la disposición activa. El host suministra el nuevo ID de instancia. La factoría devuelve un StagedEffect con su backend y una función de descarte. Cuando el cliente llama a apply_effect_insertion, el host confirma, vuelve a comprobar la oferta y la identidad, y verifica la lectura de la disposición antes de publicar la nueva revisión. La función de descarte libera el efecto cuando la reversión está confirmada. Si la reversión no se puede verificar, el host cierra la sesión y deja la recuperación al adaptador. Ejecuta python examples/sdk/tools-editing/check_native_effect_insert.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para reproducirlo con complementos nativos.

La conexión que solicitó la inserción puede llamar a undo_effect_insertion con la revisión confirmada. El host verifica la disposición con el efecto insertado, restaura el orden original y verifica la lectura antes de quitar la instancia nueva de los clientes conectados y liberar su backend. Si se revierte un Undo fallido, el efecto permanece activo para reintentar. La prueba nativa comprueba que los bytes de estado de VST3 sobreviven a la inserción y a Undo.

<a id="insert-and-undo-from-an-external-client"></a>
### Insertar y deshacer desde un cliente externo

Con un host habilitado y permiso para la pista, usa apply-effect-insert, undo-effect-insert y read-effect-insert-receipt por el canal. MCP usa ostf_apply_effect_insert, ostf_undo_effect_insert y ostf_read_effect_insert_receipt. La pista debe incluir insert en supportedOperations. Apply recibe proposal y requestId y devuelve un instanceId asignado por el host. Undo recibe el projectRevision confirmado y su propio requestId. La consulta recibe requestId. Un reintento con el mismo ID y los mismos bytes de propuesta o la misma revisión de Undo recupera el resultado original. Ejecuta la prueba nativa con --mcp y las dependencias opcionales de MCP para verificar un cliente separado.

<a id="save-an-inserted-effect-and-undo-in-ostfp"></a>
### Guardar un efecto insertado y deshacerlo en OSTFP

Ejecute python examples/sdk/tools-editing/check_native_effect_insert.py --saved VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE. El host de referencia en Python vincula una pista a un canal de Production. Tras la confirmación, guarda el nuevo orden de dispositivos y su estado con una escritura condicional en SQLite. El Manifest vincula el nuevo recurso de estado a sus bytes en el paquete. Undo restaura el OSTFP anterior byte por byte y libera la instancia añadida. El ejemplo comprueba la pérdida de una respuesta, un guardado concurrente y la conservación del enrutamiento, el Score y el WAV.

La prueba --saved también inicia un host MCP separado con los módulos VST3 y CLAP de prueba locales. Compara el formato y el ID del plug-in guardados con las entradas locales aprobadas y restaura del paquete la ganancia 75 de CLAP. La conexión nueva ve el mismo orden y el mismo ID de instancia. La propuesta original, el resultado y Undo pertenecen a la sesión anterior.

La misma prueba envía cuatro muestras Float32 a un VST3 con una ganancia del 50%. Tras la inserción copia la salida mono a ambas entradas de un CLAP con una ganancia del 75%. Una entrada de -0.5 produce -0.25 antes de insertar, -0.1875 por canal tras insertar y reabrir, y -0.25 en mono tras Undo.

Ejecute python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py --insert VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE para probar la cancelación desde un cliente MCP independiente antes y después de guardar la inserción y Undo. Compruebe que el paquete se conserva si se cancela antes de guardar y recupere el resultado original si se cancela después. La prueba usa los modos DELETE y WAL de SQLite.

<a id="preview-removal-of-an-existing-effect"></a>
### Previsualizar la eliminación de un efecto existente

Ejecute python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE. El host de referencia en Python acepta una propuesta remove-effect sobre effect-chain con projectId, projectRevision, trackId, instanceId y el orden exacto before. La conexión debe tener permiso para previsualizar la eliminación y ver toda la cadena. La prueba devuelve automation y sidechain para un VST3 con referencias guardadas, incluso una cadena lateral deshabilitada. Si un CLAP carece de esas referencias, devuelve el orden restante propuesto. Ambas respuestas conservan el proyecto. La vista previa abarca un único documento de Production compatible.

La misma prueba utiliza el adaptador de guardado y el cliente de referencia en el proceso. Llame a apply_effect_removal con los bytes de la propuesta y a undo_effect_removal con la revisión en que se aplicó. Ambas operaciones requieren confirmación del host. El adaptador comprueba de nuevo las referencias antes de preparar la retirada y conserva todos los recursos de estado y sus vínculos. El host retira la instancia del catálogo activo y la conserva para Undo desde la conexión original. Undo vuelve a asociar la misma instancia y restaura el paquete exacto.

Cuando el host habilita la comprobación de dependencias, el canal ofrece preview-effect-remove y MCP ofrece ostf_preview_effect_remove. Ambos aceptan la propuesta como texto y muestran la misma vista previa de solo lectura.

Cuando el host habilita la escritura, use apply-effect-remove, undo-effect-remove y read-effect-remove-receipt por el canal. MCP ofrece ostf_apply_effect_remove, ostf_undo_effect_remove y ostf_read_effect_remove_receipt. Apply recibe proposal y requestId, y Undo recibe projectRevision y requestId. Reenvíe exactamente la misma propuesta o revisión de Undo con el mismo ID para recuperar el primer resultado sin repetir la operación. Solo la conexión original puede leer el resultado mientras conserve el acceso.

La prueba de cancelación ejecuta check_saved_effect_mcp_cancellation.py --remove con las mismas cuatro rutas de módulos de prueba. Cancela la retirada y Undo antes y después de la confirmación de SQLite en los modos DELETE y WAL.

La prueba de inserción nativa guardada también retira el CLAP por MCP y reabre ese punto de guardado en otro proceso con solo la factoría VST3. Comprueba que el recurso de estado del CLAP conserva sus bytes y que el VST3 restante recupera la ganancia y el PCM mono.

<a id="piano-roll-tools"></a>

<a id="piano-roll-tools"></a>
## Herramientas Piano-roll

El espacio de trabajo de puntuación Python y una revisión de la herramienta de referencia separada 1 JSON para un Core independiente 6.0.0 Clip.

```mermaid
sequenceDiagram
  participant H as Workspace host
  participant T as OSTF Tool
  participant S as SQLite score
  T->>H: Operation descriptor
  H->>T: Request with revision and selected data
  T->>H: Proposal with request SHA-256
  H->>H: Validate and show preview for approval
  H->>S: Apply approved change and record Undo atomically
  S-->>H: Saved revision for reopen or Undo
```

| Operation | Target | Selección de alojamiento | Propuesta de instrumento |
|---|---|---|---|
| `read-piano-roll` | `piano-roll-range` | Rastreo, Clip y ventana fuente-tick | Sólo lectura. Recibe notas intersectorias y eventos MIDI guardados en la ventana. |
| `place-notes` | `empty-note-clip` | Ventana y ventana host-reserved Nota IDs | `{noteId,startTick,endTick,pitch}` para cada nueva nota. Un Clip melódico vacío y habilitado con puertas no superpuestas. |
| `edit-note-gates` | `note-selection` | Ventana y seleccionado lanzador Nota IDs | `{noteId,startTick,endTick}` o `{noteId,delete:true}` para cada nota cambiada. La identidad de la nota distingue las parcelas superpuestas. |
| `edit-midi-event-values` | `midi-event-selection` | Ventana y evento guardado seleccionado IDs | `{eventId,before,after}` para CC, PC, curva de campo, presión de canal o presión polifónica. Se mantienen la posición, el tipo y el tratamiento. |

Uso `ostf-score-edit tool-describe` para el descriptor de host. Para un descriptor de Herramienta guardado en `TOOL.json`, llama `ostf-score-edit tool-request DB OP --base BASE --track TRACK --clip CLIP --ticks START END --tool-description TOOL.json`. Añadir repetido `--new-id`, `--note` o `--event` para la edición correspondiente. Las ediciones requieren `edit-transaction`. La operación de lectura tiene su propia capacidad y nunca entra en la transacción de escritura.

Los devueltos `request` cadena codifica el sobre UTF-8 JSON exacto. Envía sus bytes sin reserializar. Es... `input` lleva el espacio de trabajo `base`, `selection: {trackId,clipId,startTick,endTick,ids}` y los asuntos pertinentes `notes` o `midiEvents` arrays con IDs y valores guardados. La ventana está media abierta. Una nota `startTick` y `endTick` conserva su puerta original. Las puertas nuevas y modificadas deben encajar dentro de la ventana, así como el Clip compatible. Una nota puede ser eliminada si su puerta original intersecciona la ventana y su ID está explícitamente seleccionado.

El archivo de respuesta contiene `{requestSha256,changes}`, donde el digesto cubre los bytes de solicitud original y `changes` contiene 1–64 hileras distintas de la mesa. El host suministra todos los IDs de Notas reservados. La solicitud y respuesta tienen un límite de 65.536 bytes. Para ediciones, llame `preview DB OP REPLY.json` y `apply DB OP REPLY.json` con la misma selección, descriptor y base. Aplicar adicionalmente requiere la vista previa `--approve TOKEN`. El host recomputa y valida la solicitud y el candidato dentro de la transacción. Una solicitud desajustada, base estanca o rendimientos de valor MIDI estancados `SDK.STALE_ARTIFACT`. Las operaciones ineligibles, el exceso de selección y los campos de carga útil inválidos son rechazados antes de ahorrar. Un candidato sin cambios no crea paso Undo. La Herramienta no tiene acceso por vía o espacio de trabajo a través de este protocolo.

```sh
python -B examples/sdk/tools-editing/check_piano_roll_tools.py sdk/python/src
```

El script prueba diferentes procesos de host y Tool, cheques de selección y revisión, los cinco tipos de eventos MIDI editables, la salida persistió después de la reapertura y el Deshacer exacto. La vista previa Python CLI cubre el núcleo independiente. Las ediciones de notas de dependencia, ediciones OSTFP, transportes de plug-in nativos y verificación externa de DAW tienen requisitos de aceptación separados.

## Managed Project Sync

Corre desde la raíz del repositorio después de construir el SDK de TipoScript.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation sync --no-build-isolation
```

[Python host](../../../../../../examples/sdk/tools-editing/managed_sync.py) · [Cliente de JavaScript](../../../../../../examples/sdk/tools-editing/managed-sync-client.mjs) · [API](../../../sdk/python/README.md#managed-project-sync-preview) · [Referencia nativa separada](#verify-the-native-project-sync-binding)

| Revision | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Host | Abrir | Añada la escala | Undo | Redo | Undo | Nueva edición |
| Score | A | B | A | B | A | B |

**EN** La rueda de desarrollo mantiene la nota seleccionada durante una edición de armonía. El estrechamiento de notas deja caer la selección de escala. Un cliente de la JS separado salta a la revisión 3 y rechaza la revisión retardada 2. El anfitrión rechaza la revisión 1 incluso cuando los bytes de puntuación coinciden de nuevo. Un nivel de Deshacer en memoria. No se ha probado ninguna recuperación externa de DAW o disco.

**japonés** La rueda de desarrollo mantiene las notas seleccionadas incluso después de cambiar el acorde, y la selección de escala se puede eliminar si se reduce el poder a la nota solamente.Los clientes de JS en otro proceso estarán sujetos a revisión 2 retrasados al recibir la revisión 3.Revisado 1 propuesta expirará incluso si se restablece la puntuación.Undo es un paso en la memoria.Recuperación de DAWs externos y fallas de preservación no es elegible.

**ES** La selección de notas se conserva al editar la armonía. Al limitar la vista a notas se pierde la selección de escala. El cliente JS rechaza la revisión 2 tardía tras la 3. La revisión 1 caduca aunque coincidan los bytes. Una operación de deshacer en memoria, sin DAW externa ni recuperación en disco.

**Chino** Preserve seleccionadas notas después de las ediciones de armonía. Selección de escala clara cuando los permisos se estrechan a las notas. Después de la revisión 3, el cliente independiente de la JS rechaza la revisión retardada 2.

## Stored Project Sync

Ejecute el [Gestión de comandos Project Sync](#managed-project-sync) para ejecutar
[el consumidor SQLite](../../../../../../examples/sdk/tools-editing/stored_sync.py) contra la rueda de desarrollo Python instalada.
[API y reglas de recuperación](../../../sdk/python/README.md#stored-project-sync-preview) · [Ejemplo de referencia recibido](#recover-a-lost-save-response-by-operation-id)

| Revisión del almacenamiento | 1 | 2–3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- |
| Writer | Create | Otra ventana | Retry after lost reply | Deshacer, respuesta perdida | Otra ventana | Anfitriona reabierta |
| Marcado almacenado | Original | Original | Edited | Original | Edited | Original |

**EN** Un ahorro conflictivo deja la edición local en memoria. Revise ambas versiones antes de descartarla. Replaying the receipt for revision 5 cannot overwrite revision 6. Las ediciones no salvadas no sobreviven a cerrar la sesión.

**japonés** Incluso si los conflictos de ahorro, la puntuación en la edición permanece en memoria.Comprobar ambos contenidos antes de descartar.Revisado 6 no será sobrescrito incluso si vuelve a preguntar el resultado guardado de la revisión 5.Se pierden ediciones sin guardar cuando la sesión está cerrada.

**ES** Un conflicto conserva la edición local en memoria. Revise ambas versiones antes de descartarla. Consultar el recibo de la revisión 5 no sobrescribe la 6. Los cambios sin guardar se pierden al cerrar la sesión.

**Chino** El tiempo pendiente de conservación sigue existiendo.Un libro para ambas partes.Revisado 5 Revisado Sobrevivencia Revisada 6.La llamada cerrada no fue salvada.
