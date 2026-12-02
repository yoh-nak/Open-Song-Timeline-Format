# Use OSTF in a DAW without OSTF integration

[![English](../../images/nav/lang-en.svg)](../en/external-ostf.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/external-ostf.md) [![Español](../../images/nav/lang-es.svg)](../es/external-ostf.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/external-ostf.md)

Follow a third-party singing instrument and a second plug-in as they open, share and save a song.

<a id="open"></a>

## The plug-in opens OSTF and sends audio to the mixer

![An external OSTF file goes into a singing plug-in and the DAW receives its audio](../../images/external-ostf/en/open.svg)

Choose an external `.ostf` or `.ostfp` in the singing instrument. It reads the melody and lyrics supported by its importer and sends singing audio through the DAW’s ordinary audio path. A second plug-in that opens the same file independently gets its own working state.

<a id="share"></a>

## Two plug-ins follow the same song revision

![Two plug-ins share revisions and Undo through one manager](../../images/external-ostf/en/share.svg)

When both plug-ins join the same user-selected manager, they can share one song. After A edits a lyric, the manager commits the revision and B fetches its authorized view. A proposal based on an old revision is rejected. Undo publishes a new revision.

<a id="save"></a>

## Saving the OSTF song and saving the DAW project

![The manager stops an overwrite when external storage has changed](../../images/external-ostf/en/save.svg)

The plug-in’s Save OSTF action and the DAW’s Save Project action are separate. In a shared session the manager handles OSTF saving. If storage has changed externally, the overwrite stops and the working revision can be exported to a different destination.

The diagrams explain the draft contract. The SDK reference exercises verify an in-process manager and a SQLite save conflict. Native VST3/M4L connections, cross-product transport, and conditional replacement of ordinary files are open verification tasks.

[Interoperability draft](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [SDK reference exercises](../../../examples/sdk/daw-extensions/README.md#manage-an-external-session) · [OSTF overview](../../OVERVIEW.md)
