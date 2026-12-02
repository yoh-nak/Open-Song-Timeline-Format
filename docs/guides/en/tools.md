# How OSTF Tools works

[![English](../../images/nav/lang-en.svg)](../en/tools.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/tools.md) [![Español](../../images/nav/lang-es.svg)](../es/tools.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/tools.md)

Follow one edit from discovery to save, Undo and synchronization. Tool A adds an A minor scale. Tool B continues to display its selected notes while reading the new harmony in the background.

[Open, share and save an OSTF song in a DAW without OSTF integration](external-ostf.md)

<a id="discovery"></a>

## The DAW discovers which edits it can offer

![The DAW discovers which edits it can offer](../../images/tools/en/discovery.svg)

After loading a VST3, the DAW queries the live component for the shared OSTF Tools IID. The descriptor lists revisions, operations, targets and required host features. Scale editing needs a harmony selection and a host that can commit the edit and offer Undo. Score reading and Tool hosting have their own support requirements.

<a id="transaction"></a>

## The DAW checks the proposal and applies it to the project

![The DAW checks the proposal and applies it to the project](../../images/tools/en/transaction.svg)

To add a scale in `[480, 960)`, the DAW sends source Score PPQ, the range and intersecting chords and scales. The Tool proposes an addition. The DAW checks the selected project and revision, scope and references before committing a single edit. Stale proposals and changes outside the selection are rejected. The DAW owns Save and Undo.

<a id="sync"></a>

## A Tool in another window refreshes its background view

![A Tool in another window refreshes its background view](../../images/tools/en/sync.svg)

A DAW with Project Sync sends a revision notice to every subscribed Tool in the same project after an in-memory commit. Tool B retrieves authorized harmony even if harmony is outside its display. The notice carries the revision and the Tool fetches the data separately. If Undo advances the project to revision 43, a late reply for 42 is discarded.

While disconnected or waiting for a fresh view, the Tool cannot commit an edit based on its old background data.

<a id="transport"></a>

## What crosses the VST3 boundary

![What crosses the VST3 boundary](../../images/tools/en/transport.svg)

The shared edit JSON carries the revision, operation, target and input. The VST3 proposal interface queries the reply size and then copies the reply. The DAW validates it. Sync has a separate experimental interface. After the callback returns, the Tool captures an authorized immutable view. Real-time performance events use a separate path.

The request in the diagram is encoded as follows.

```json
{
  "revision": 1,
  "operation": "edit-scale",
  "target": "harmony-range",
  "input": {
    "ppq": 960,
    "startTick": 480,
    "endTick": 960,
    "chords": [
      {
        "id": "chord.1",
        "start": 0,
        "duration": 3840,
        "label": "Am"
      }
    ],
    "scales": []
  }
}
```

For synchronization, the DAW signals a revision through `IProjectSyncTool.projectChanged`. The Tool requests that revision or newer through `IProjectSyncSource.capture`. It can read a large view in chunks using `IProjectSyncView.copy`; all chunks come from the same snapshot.

<a id="storage"></a>

## What survives saving and reopening

![What survives saving and reopening](../../images/tools/en/storage.svg)

An accepted scale is saved in Core `harmony.scales[]`, and a velocity edit updates the selected Note's `velocity`. When saving an OSTFP, the DAW updates the Manifest and affected bindings for the new Score. Production Session can retain supported Tool configuration and state. Another DAW can read the saved Core fields it supports without installing the original Tool.

## Current coverage and implementation references

The required Editing Profile operations are velocity changes, note splitting and scale additions. Reference hosts verified save, reopen and Undo. The Windows test VST3 verified discovery, proposals and synchronization across two instances. Third-party DAW integration, bundle scanning and general real-time performance processing have separate verification scopes.

[Editing Profile](../../read/en/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [Project Sync specification](../../read/en/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) · [Reproduce the VST3 test](../../read/en/examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) · [C++ interface](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp)
