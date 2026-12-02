<a id="compare-ostf-tools-edits-in-two-hosts"></a>
# Comparación de las ediciones de OSTF Tools en dos hosts

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/tools-editing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/tools-editing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/tools-editing/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/tools-editing/README.md)



Las muestras de JavaScript y Python funcionan la misma herramienta de prueba. Cada anfitrión construye su propia solicitud desde la misma puntuación y selección, valida la respuesta con su SDK, realiza la edición, reabre el archivo guardado y restaura los bajos originales con Undo. La selección llega en orden de clic reverso y cada anfitrión reconstruye la orden Clip salvada.

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

Desde la raíz del repositorio, construye el SDK TypeScript utilizando sus requisitos de construcción local documentados y ejecuta la comparación. El anfitrión de Python importa la fuente SDK en este checkout.

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| Operation | Resultados verificados después de la reapertura |
|---|---|
| Velocity | Las primeras notas seleccionadas cambian de 100 a 90; todos los otros campos y notas se conservan. |
| Split | Una nota en un Clip en Score Tick 30720 se convierte en dos notas relativas al Clip en 0 y 960, con una franja. El ID original permanece en la primera nota. Cada host asigna un ID diferente para el segundo. |
| Scale | La herramienta lee un cruce de corda Am en la selección y añade una escala menor A en el rango seleccionado `[480, 960)`. |

La comparación verifica cada resultado contra los datos de puntuación esperados. Compare la solicitud y la propuesta de JSON por valor, verifica los pines Manifest, verifica los bajos de Undo exacto y realiza editoriales falladas o declinadas en ambos formatos de archivo. El trabajo se realiza en copias temporales de la [demo](../../../../../../examples/6.0/a-path-into-the-chorus.ostf). El test derive una entrada de puntuación solo al excluir las referencias líricas.

La herramienta de prueba funciona como un subproceso a través de la entrada y la salida estándar. Los anfitriones de muestras utilizan almacenamiento de un único autor y inyectan una revisión competitiva antes de comprometerse a ejercer una rechaza. Los DAWs reales deben vincular la misma transacción a su propio almacenamiento atómico y UI Undo. El descubrimiento de plug-in binario y el audio de tiempo de funcionamiento están fuera de esta comparación.

[OSTF herramientas para editar perfiles](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
