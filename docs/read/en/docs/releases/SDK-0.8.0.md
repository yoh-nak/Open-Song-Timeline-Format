# SDK 0.8.0 release candidate

[![English](../../../../images/nav/lang-en.svg)](SDK-0.8.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.8.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.8.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.8.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.8.0.md)



This development version adds three operations to the TypeScript/JavaScript and Python SDKs. Applications can keep their existing OSTF files. The published specification is OSTF 6.0.0.

Read the recorded controller, pressure and bend events within a selected clip range. Positions are on the source timeline.

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [MIDI](../../../../guides/en/score.md#midi-messages)

Compare a supplied file with one Core resource ID. A saved hash can confirm the take. When the score has no hash, the result identifies the file that was supplied.

`inspectSuppliedCoreResource` · `inspect_supplied_core_resource` · [Daybreak](../../../../OVERVIEW.md#standalone-media)

An editor opening an older song can keep the original take beside the upgraded score. This development API accepts standalone Core 5.4.0 and produces Core 6.0.0 for songs supported by the converter.

`migrateCoreWithSuppliedResources` · `migrate_core_with_supplied_resources` · [Core 5.4 → 6.0](../../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

C++ and Rust continue as previews. The audio and project examples use local files. Networking, media decoding and real-time MIDI playback belong to the host.

[Efficient Exchange](../../../../guides/en/workshop.md#exchange) · [SDK API](../../../../../sdk/reference/README.md)
