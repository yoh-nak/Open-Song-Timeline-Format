# OSTF interoperability for DAW extensions

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

**Reading guide to the development draft.** A singing instrument, effect or Max for Live device may import a file, read a scoped view of the host project, follow committed revisions or propose edits. These capabilities are negotiated independently where applicable. Reading is required for live sync and proposals. Each extension can use the capabilities it needs without claiming the OSTF Tools Editing Profile.

<a id="external-session"></a>

On a DAW without OSTF integration, extensions can open or save external OSTF files independently. Live sharing between products requires a common session manager, explicit participation and compatible bindings. The manager commits changes, notifies authorized participants and guards against saving over external edits. Saving the DAW project and saving the shared OSTF remain separate operations in this mode. [External file and shared session draft](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

The TypeScript/JavaScript and Python SDKs now provide an in-process session manager with scoped reads, revision-checked commits, Undo/Redo, and conditional save. The paired examples exercise a conflicting update from a second SQLite connection. Cross-product transport and DAW plug-in bindings are still open. [Implementation and examples](../../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

| Use | Result |
| --- | --- |
| Import a file | Work locally. Export explicitly to share changes. |
| Read or follow the project | Use an authorized, revision-pinned view. Refresh after a commit, Undo or Redo when synchronization is supported. |
| Propose an edit | The DAW validates the exact project, base revision, permissions and operation. The user explicitly applies it. The DAW owns the atomic edit, save and Undo. |

A singing instrument chooses one note trigger source per part and outputs audio to the mixer. An effect uses host audio plus authorized context such as tempo or song sections. Each prepares data off the real-time audio path. Normal audio output does not persist project edits. Neither a VST3 installation nor JSON sharing implies live host support. The draft defines runtime behavior. Dedicated transport bindings and independent interoperability still need verification.

Revision 1 of the read and sync profile defines negotiated scopes, Source Tick ranges, response limits, revision-pinned views and revocation. The reference exercise gives a singing instrument the lyrics and an effect the section timing, then checks that both refresh after the host edit and Undo. [Full Japanese draft and diagram](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) · [Reference exercise](../../../../../examples/sdk/daw-extensions/README.md)

The JavaScript IPC example connects an editor and an effect in separate processes. After a title edit, the effect refreshes only its section timing. Reopening the session requires a fresh subscription. [Process diagram and example](../../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

The manager can replace the grant on a connected participant's channel. After Undo, the participant rejects a delayed reply from its old subscription and refreshes only the newly authorized section view. [Grant replacement diagram](../../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

A new manager process reopens the score from SQLite. It recovers the saved bytes and starts a new revision sequence. Unsaved changes and earlier subscriptions belong to the previous session. [Restart diagram and example](../../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

The SQLite example compares storage revisions to detect conflicting saves, even if another manager restores the same bytes. A failed save retains the local edits. [Save conflict diagram and example](../../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

The SQLite adapter can save the score and the receipt for a specific operation together. If the response is lost, the manager reads the receipt to confirm which operation committed. [Lost save reply diagram](../../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

The JavaScript and Python reference processes open the same SQLite file and read each other's save receipts. [Cross-language example](../../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

The manager can explicitly reload a verified score saved to the same storage when the session has no unsaved changes. A changed score publishes a fresh revision to existing subscribers and resets Undo and Redo. [Reload diagram](../../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

The manager can record a save's operation ID, base revision and exact byte identity before sending it. After a restart, the manager can use this record to confirm the original operation without retaining the score bytes in the journal. [Interrupted save diagram](../../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)
