# Compare OSTF Tools edits in two hosts

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/tools-editing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/tools-editing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/tools-editing/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../examples/sdk/tools-editing/README.md)



The JavaScript and Python samples run the same test tool. Each host builds its own request from the same score and selection, validates the reply with its SDK, commits the edit, reopens the saved file and restores the original bytes with Undo. The selection arrives in reverse click order and each host rebuilds the saved Clip order.

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

From the repository root, build the TypeScript SDK using its documented local build prerequisites and run the comparison. The Python host imports the SDK source in this checkout.

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| Operation | Result checked after reopening |
|---|---|
| Velocity | The first selected note changes from 100 to 90; all other fields and notes are preserved. |
| Split | A note in a Clip at Score Tick 30720 becomes two Clip-relative notes at 0 and 960, with a gap. The original ID stays on the first note. Each host allocates a different ID for the second. |
| Scale | The tool reads an Am chord crossing into the selection and adds an A minor scale in the selected range `[480, 960)`. |

The comparison checks each result against expected Score data. It compares request and proposal JSON by value, verifies Manifest pins, checks byte-exact Undo and exercises failed or declined edits in both file formats. The work happens on temporary copies of the [demo](../../../../../../examples/6.0/a-path-into-the-chorus.ostf). The test derives a score-only input by excluding lyric references.

The test tool runs as a subprocess through standard input and output. The sample hosts use single-writer storage and inject a competing revision before commit to exercise rejection. Real DAWs must bind the same transaction to their own atomic storage and UI Undo. Binary plug-in discovery and runtime audio are outside this comparison.

[OSTF Tools Editing Profile](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
