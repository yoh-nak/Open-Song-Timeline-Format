<a id="sdk-080-release-candidate"></a>
# Candidato de publicación del SDK 0.8.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.8.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.8.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.8.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.8.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.8.0.md)



Esta versión en desarrollo añade tres operaciones a los SDK de TypeScript/JavaScript y Python. Las aplicaciones pueden seguir usando sus archivos OSTF. La especificación publicada es OSTF 6.0.0.

Lee los eventos de controlador, presión y bend registrados en un intervalo del clip, en la línea de tiempo de origen.

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [MIDI](../../../../guides/es/score.md#midi-messages)

Compara un archivo con un ID de recurso de Core. Un hash guardado puede confirmar la toma. Si falta el hash, se obtiene la identidad del archivo recibido.

`inspectSuppliedCoreResource` · `inspect_supplied_core_resource` · [Daybreak](../../../../OVERVIEW.es.md#standalone-media)

Un editor que abre una canción antigua puede conservar la toma junto al archivo actualizado. Esta API en desarrollo convierte archivos Core 5.4.0 independientes a Core 6.0.0 dentro del alcance del conversor.

`migrateCoreWithSuppliedResources` · `migrate_core_with_supplied_resources` · [Core 5.4 → 6.0](../../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

C++ y Rust siguen en vista previa. Los ejemplos usan archivos locales. La red, la decodificación de audio y la reproducción MIDI en tiempo real corresponden al anfitrión.

[Eficiente intercambio](../../../../guides/es/workshop.md#exchange) · [SDK API](../../../../../sdk/reference/README.es.md)
