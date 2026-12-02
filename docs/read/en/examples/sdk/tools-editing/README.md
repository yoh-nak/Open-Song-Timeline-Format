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

In the portable run, the test tool runs as a subprocess through standard input and output. Both portable hosts use single-writer storage and inject a competing revision before commit to exercise rejection. Real DAWs must bind the same transaction to their own atomic storage and UI Undo. Runtime audio is outside the comparison.

## Run the Windows VST3 comparison

Use the existing LLVM-MinGW, VST3 SDK header root and jsoncons 1.5.0 include root. Set `$vstSdk` and `$jsoncons` to those include paths. Build the TypeScript SDK first.

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

The loader opens the built module and calls the common proposal interface. For every operation and file format, the comparison checks a successful edit, a stale revision before commit, a conflicting edit before Undo, a decline and an unavailable host feature. The Python host reopens the SQLite database after commit and Undo. The checker verifies the stored revision and confirms that an unrelated project is preserved. The JavaScript host uses file replacement.

[OSTF Tools Editing Profile](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
