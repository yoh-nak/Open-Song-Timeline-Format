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

En el curso portátil, la herramienta de prueba funciona como un subproceso a través de la entrada y la salida estándar. Ambos hostes portátiles utilizan almacenamiento de un único autor y inyectan una revisión competitiva antes de comprometerse a ejercer una rechaza. Los DAW reales deben vincular la misma transacción a su propio almacenamiento atómico y UI Undo. El audio de Runtime está fuera de la comparación.

<a id="run-the-windows-vst3-comparison"></a>
## Descargar la comparación de Windows VST3

Utilice el LLVM-MinGW existente, la raíz del título SDK VST3 y los jsoncons 1.5.0 incluyen la raíz. Sitio `$vstSdk` y `$jsoncons` Entre ellos se incluyen los caminos. Construye el TypeScript SDK primero.

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

El cargador abre el módulo integrado y llama la interfaz de propuesta común. Para cada operación y formato de archivo, la comparación verifica un edito exitoso, una revisión de la mesa antes de comenzar, un edito conflictivo antes de Undo, un declive y una característica host inaccesible. El anfitrión de Python reabre la base de datos SQLite después de cometer y Undo. El checker verifica la revisión almacenada y confirma que se conserva un proyecto no relacionado. El host JavaScript utiliza la sustitución de archivos.

[OSTF herramientas para editar perfiles](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
