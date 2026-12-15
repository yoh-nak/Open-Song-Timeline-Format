<a id="ostf-toolsの発見インストール仕様案"></a>
# OSTF Tools Discovery and Installation Draft

[![English](../../../images/nav/lang-en.svg)](OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)



Draft for review. An OSTF Tools installer and any DAW can use the same locations and descriptors to run the existing Editing Profile with discovered tools. A DAW's plug-in scan can invoke independent VST3, AU, CLAP and OSTF Tools discovery. Each DAW controls layout and sorting. In the first edition, the DAW discovers installed tools and both parties check capabilities after the user makes a selection. For a tool to find an already running DAW, this draft proposes an invitation to a DAW selected by the user. The placement, connection and persistence rules below are proposals.

This draft covers finding and using installed local editing tools. Audio and MIDI transport are outside its scope. A DAW that lists instruments and effects on the same screen records the native plugin format and OSTF Tools connection type independently for each candidate.

```mermaid
flowchart LR
    scan["DAW scan command"] --> native["VST3 / AU / CLAP scanners"]
    scan --> manifest["Read OSTF Tools descriptors"]
    manifest --> local["List local candidates"]
    local --> select["User selects a Tool"]
    select --> runtime["Connect and verify runtime capabilities"]
    runtime --> editing["Editing Profile proposal, preview, Apply and Undo"]
```

DAW reads the OSTF Tools installation descriptor, and the tool reads the DAW compatible version and host features when connected. The scan results of VST3, AU, CLAP and the parameters catalogue of the plugins already loaded are different from the registration information. Even if you are gathered on a common screen, success and failure of each scanner can be treated independently.

<a id="現行契約と追加が必要な契約"></a>
## Existing and proposed contracts

| Area | Reuse from existing contracts | Additions in this draft |
| --- | --- | --- |
| Capability queries | `ToolCapabilities` The `revisions` Operations and objects.`requiredHostFeatures`. By TypeScript. `parseDraftToolDescription` / `negotiateDraftTool` and Python. `parse_draft_tool_description` / `negotiate_draft_tool` Check and agree. | Prelaunch installation descriptor, tool ID, version, target environment and endpoint. Check live capabilities against the prelaunch declaration. |
| Edit proposals | Revision 1 `revision`and`operation`and`target`and`input` Input and output of each operation. of SDK. `encodeDraftToolProposalRequest` / `encode_draft_tool_proposal_request` and existing scope with editing API. | The boundaries of the message with independent processes, success, resignation, failure, request ID, and connection life. If you need to transfer the permanent setting, put it on the connection side. |
| Save and Undo | DAW manages choices, permissions, preview and confirmations, re-checks the modifications and saves one editing. Save Core/OSTFP, reopen, and Undo follows the current profile | Tools to be re-selected on another PC and storage conditions to keep the set when the tool is missing. |
| Verification | JavaScript and Python reference hosts, common `tool.mjs`, and existing fixtures for success, failure and saving | Cross-platform testing from pre-start scan to real connection with common installation layout |

JavaScript and Python reference hosts the Node tool that is specified during running. `describe` Call for the proposal processing. This will prove that the current editing agreement can be reused in a different process. The shared IID of VST3 can be used as a different connection method. The local pipes/MCP examples in the parameters catalogue are reference examples for audio sources and effects that have already been loaded, and the common search points or pre-start indicators of the installed OSTF Tools are not defined.

[Editing Profile](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [TypeScript API](../../../../sdk/typescript/src/tool-negotiation.ts) · [Python API](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py) · [Host and Tools.](../examples/sdk/tools-editing/README.md) · [The Parameters Catalog.](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

The current TypeScript and Python SDK are reused to describe the capacity parts, agreements, symbolization of proposals, and scope-based writers. Type of file. `host.mjs` You can choose SQLite. `host.py` Call the tools specified in the test. Standard directory exploration, pre-start description and runtime capacity combination, permanent stdio connection, transplantable tool reference within the project will be a contract that will be added to this reference path.

develop has a reference implementation of these additional contracts to test scans, candidate solutions, local approvals, and frame-based stdio connections. At the time of adoption, the behavior observed in the reference implementation is verified in light of the specific compliance conditions.[Discover and Connecting.](../examples/sdk/tools-editing/README.md#plan-search-roots-for-the-discovery-draft)

| Operations | Re-use by TypeScript/JavaScript | Re-use in Python. |
| --- | --- | --- |
| Change note velocity | `writeDraftCoreNoteVelocities` / `writeOstfpNoteVelocities` | `write_draft_core_note_velocities` / `write_ostfp_note_velocities` |
| Split notes | `writeDraftCoreNoteSplits` / `writeOstfpNoteSplits` | `write_draft_core_note_splits` / `write_ostfp_note_splits` |
| Add scales | `writeDraftCoreScaleAdditions` / `writeOstfpScaleAdditions` | `write_draft_core_scale_additions` / `write_ostfp_scale_additions` |

These writers create preserved candidates. The reference host creates a preview from its candidate and re-check the project modifications after the user’s confirmation to save and manage the Undo. Another DAW will also implement the responsibilities of this host side in accordance with its own project model.

The conformity declaration indicates “Editing Profile revision 1” and “Discovery and Connection Specifications” individually. The existing hosts and tools that use the first via VST3 will continue to show the suitability range of editing operations. The new connection method carries the same editing requirements and does not add new required items to the core/OSTFP music data or the existing VST3 interface.

<a id="配置と探索順"></a>
## Installation and search order

Here is the recommended subdirectory for OSTF Tools. Installers solve the standard route of the platform,`<toolId>/<version>/ostf-tool.json` Place the file in the same package. The usual update provides a new version and publishes the closed packages in a single time. The existing version does not update the same pass and does not apply to running connections even if replacement is needed.

Scans are limited to this depth of each route. The name and description of the folder. `toolId`、`version` The items that are not in accordance with the temporary name or layout rules during the installation path will not be nominated. The XDG default for Linux is used when the corresponding environmental variables are unset or empty. If specified, each element shall be verified individually and not treated as an empty element or relative path creation directory.

A missing search root yields no candidates. Unreadable roots and invalid descriptors yield no candidates and carry separate diagnostics. Continue with the other roots in every case. Compare descriptor values and enumerated directory names using the same string rules on case-insensitive filesystems. Reject installation of a version whose name collides in the same root.

In the initial version, the installer prepares the distribution in the same file system as the target root and publishes the version directory after verification. You can also search for the existing version. When deinstall, it will first be removed from the candidate and processed after the connection is terminated if you cannot remove the file in use. Any operation does not touch the tools references or settings within the project.

| OS | Per user | System-wide |
| --- | --- | --- |
| Windows | `%LOCALAPPDATA%\OSTF\Tools` | `%ProgramData%\OSTF\Tools` |
| macOS | `~/Library/Application Support/OSTF/Tools` | `/Library/Application Support/OSTF/Tools` |
| Linux | `$XDG_DATA_HOME/ostf/tools`. When not set up. `~/.local/share/ostf/tools` | `$XDG_DATA_DIRS` All of the passes. `ostf/tools` to put it. When not set up. `/usr/local/share/ostf/tools`、`/usr/share/ostf/tools` |

Windows will be resolved with the Known Folder API. The common folder allows the installers to write only by administrators, and the general user's DAW set read and run permits. macOS uses Application Support for user areas and local areas. In Linux, you use the order of XDG and ignore relative designations. Linux system common installers are standard configuration for administrators. `/usr/local/share/ostf/tools`In the package management. `/usr/share/ostf/tools` to use. If the user environment where the installer and DAW run is different, the distributor's selected distribution will be included in the target user search settings. The search points added by users in each DAW will be saved to local settings. No search pre-addings from project documents or received descriptions are permitted. [Windows Known Folders](https://learn.microsoft.com/en-us/windows/win32/shell/knownfolderid) · [Apple File System Programming Guide](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html) · [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir/latest/)

The ID used in this Windows layout. `FOLDERID_LocalAppData` and `FOLDERID_ProgramData`. The tool’s installations and variable settings are divided, and the user’s settings do not replace the system’s common descriptions or running files. The add-on is the absolute path chosen by the user, and the search routes that point to the same entity are summarized in the first appearance. If multiple OS/CPU builds are packed together in one version directory, the same description `entryPoints` Choose them to divide. Apply priorities and version comparisons clearly so that the results do not change in the search routes and directory's listing order.

1. Retain candidates compatible with the target OS and CPU, requested tool version and settings format, and a supported connection type. The last-used version is informational. Selection follows saved compatibility conditions. Before use, compare the required operation, target, operation contract revision and host features against the static declaration. The scan output distinguishes recognized candidates from those that can be used.
2. Use a locally selected package if it is compatible with the required tool ID and its identity still matches the user's selection. A local selection can also resolve a conflict. Automatic selection searches the standard user root, additional user roots in registration order and then the standard system roots.
3. Use the highest compatible stable version from the highest-priority eligible root. Consider prereleases only when explicitly requested. If the selected ID and version occur in multiple roots with different distribution content for the current environment, report a conflict. Defer automatic launch until the user explicitly chooses a verified copy. Treat identical copies of the same full version string as one. If identity cannot be verified, treat the copies as conflicting. The scope and format of the distribution fingerprint are decisions for adoption.
4. The operation fails if the live ID or version differs from the selected candidate, live capabilities exceed the static declaration, or the required operation cannot be negotiated. To try another package after a failed connection, the user selects another candidate and creates a proposal through a new connection.

For comparison of versions, use the Priority Ranking of SemVer 2.0.0. the same. `toolId` So, compare the selected version and the candidates of the same ranking in all search points. For example, `1.2.0+build.1` and `1.2.0+build.2` They are treated in the same order as different distribution. differently `toolId` It is treated as an independent tool. [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html)

For the judgment of the same distribution, the distribution directory will be nominated, including the descriptions and the implementation files of the subject environment, the same package library, the default settings, etc. Each item in the catalogue is identified by the relative pass and SHA-256 within the package. Until the common directory format is adopted, reference implementation will return candidates of the same rank as a competition that cannot verify identity. Fingerprint consistency is used in accordance with the content, and the issuer's confirmation is treated with signature or local permission.

The full consistency of the project compares the entire edition line, including big letters and small letters, and makes the building information consistent. Area designation uses the Priority Ranking of SemVer, and in the initial version it is only targeted to stable versions. You can choose a pre-release with a fully consistent designation. If there is no one compatible version in the top search, then go to the next search.

<a id="起動前記述子"></a>
## Prelaunch descriptor

`ostf-tool.json` It is UTF-8 JSON. The initial proposal is up to 64 KiB maximum, duplicate key, lack of mandatory values, unresponse. `manifestVersion` I refuse it. The file name and pass is displayed on the UI and the tool ID is used for mechanical identification. The following example shows the package for Windows x86-64. Other distributors also have the same tool ID and product version.

```json
{
  "manifestVersion": 1,
  "toolId": "org.example.velocity-editor",
  "version": "1.2.0",
  "displayName": "Velocity Editor",
  "capabilities": {
    "revisions": [1],
    "operations": [
      {
        "operation": "edit-note-velocity",
        "target": "note-selection",
        "requiredHostFeatures": ["edit-transaction"]
      }
    ]
  },
  "settingsSchemas": ["velocity-style/1"],
  "entryPoints": [
    {
      "os": "windows",
      "arch": "x86_64",
      "transport": "framed-json-stdio-v1",
      "executable": "bin/velocity-editor.exe"
    }
  ]
}
```

- `toolId` It is a reverse domain format of small letters ASCII that is managed by the publisher. The first edition of the text contains more than three labels divided by dots and can be used by English short letters or numbers at the beginning and end of each labels, and by English short letters and numbers and hyphens on the way. Changing the name of the product or transferring it to another OS. Shared IIDs, VST3 class IDs, and instance IDs at the time of storage each have different roles.
- `version` The distribution version of the tool.`manifestVersion` This is the version of the installation descriptor.`capabilities.revisions` Version of the Operating Contract. It does not replace different versions.
- `entryPoints` A candidate for the OS/executable CPU/connection method. The run file is indicated in the relative path within the package. The host solves the pass and removes out-of-package references and OS/CPU disconformities from the candidate. When scanning, you just read the descriptions, do not load the running files and do not start the process.
- The first environmental identification. `windows`、`macos`、`linux` and `x86_64`、`arm64` I propose it. Placing multiple entry points in the same environment and connection method makes the choice unclear, so the group is unanimous. The emulation starts only when the host considers that the environment is explicitly available.
- The OS and CPU consistency is the condition to be a starting candidate. Minimum versions of the OS, Linux run environments, shared libraries, and app run restrictions do not allow candidates to start. The first edition of the test is performed with self-complete distribution in which the corresponding environment is clarified. The scope of the distribution conditions can be described in the description shall be determined by the test results.
- Recheck the identity of the selected descriptor and executable immediately before launch. Publisher trust is a decision for review. The first edition still applies DAW-local approval and OS launch restrictions. A reverse-domain ID does not prove the publisher's identity.

`executable` The relative pass is divided into letters. `/` to use. The empty element,`.`、`..`Driving designation, UNC designation refuses. The entities that have solved links and Windows junktions must also be included in the version directory. The initial entry point is a file that can be started directly and if included in the app band in macOS, the description indicates that `Contents/MacOS` The file is running inside.

<a id="接続と編集"></a>
## Connection and editing

```mermaid
sequenceDiagram
    participant Host as DAW
    participant Manifest as Installation descriptor
    participant Tool as OSTF Tool process
    Host->>Manifest: Register candidates from the static scan
    Note over Host,Tool: User selects a Tool
    Host->>Tool: Launch and send initialize
    Tool-->>Host: ID, version and live capabilities
    Host->>Tool: Send propose for the agreed operation
    Tool-->>Host: Edit proposal or decline
    opt Tool declares support for shutdown replies
        Host->>Tool: shutdown
        Tool-->>Host: Same request ID and status ok
    end
    Note over Host,Tool: Host closes standard input and checks for a clean exit
    Note over Host: Owns validation, preview, Apply, save and Undo
```

In the first edition the DAW launches its selected executable directly with an argument vector and communicates over the child process's standard input and output. It sends no project content before initialization. A frame contains a 4-byte length in network byte order and a UTF-8 JSON object. Connection version 1 sets limits and timeouts, uses stdout for messages and stderr for diagnostics. Run scanning, communications and diagnostic reads outside the audio processing thread. Multiple outstanding requests are optional, and replies echo the request ID. Disconnect, timeout and malformed messages fail the proposal. The project and tool do not choose the launch arguments, environment or permissions.

| Method | Request and Answer of the First Edition. |
| --- | --- |
| `initialize` | DAW sends the connection version, the corresponding operating contract version, the operation and the object group, and host features. The tool is in the same connection version. `toolId`、`version`The present. `capabilities` Returning the form of response. If there is no compatible connection, the initialization will return as a failure. |
| `propose` | `request` Keep in the existing 4 field operating requirements. If necessary another. `settings` Give the field the instance set. The answer is `proposal`、`declined`、`error` or any of them. The proposal uses the existing JSON format that is operational. |
| `shutdown` | The tool to respond to the end response. `params` I send you. The tool has the same requirement ID. `status: "ok"` I return it. |

The end of response. `initialize` The `result.shutdownAcknowledgement` and `true` to use when. dismissed or `false` Use the traditional procedure to close the standard entrance. Due to compatibility with existing hosts, the compatible tool can also be completed with standard input EOFs. The reference host receiving one proposal, if the end response is needed, complies with it, closes the standard entrance and then verifies the normal end and submits the proposal to a preview or application. A two-second period is set for the entire processing. Disconnection, refusal, termination, and abnormal termination are connectivity failures and, if necessary, the subprocesses are terminated.

As the host shows to the user,`not-installed`、`incompatible`、`package-conflict`、`approval-required`、`connection-failed` I propose it. The withdrawal of a proposal after the connection is treated as a normal response. If the host refused to verify the proposal and if it was unable to connect due to communication or performance capacity, it shall be distinguished and recorded.

The tool is `initialize` Know the connectivity and host functionality and return unconnected to the hosts that are not compatible. In the first version, DAW starts the discovery and connection. The way to list the DAWs that are being launched from the tool or connect to any project is considered as a different connection profile.

The reciprocal verification in this initial version will be until the DAW combines the tool ID and distribution when running, and the tool will verify the host function of the connector. The judgment of compatibility does not depend on the DAW name. If the work procedures to start the tool are also covered, it is recommended that the user sends the short-lived connection invitation issued by DAW to the tool. The invitation is linked to the DAW’s execution instances, the target project, and the authorized tool ID. To make it possible for the user to re-elect another DAW, to verify the DAW issued by the invitation and the object. The conformity test will verify that it is possible to refuse misconnection to another DAW or another project that has been launched at the same time, use by another tool, termination, reuse or cancellation of connection.

In the invitation method, the DAW selected by the user provides a temporary local connection. The launched tool submits an invitation, and after the DAW verifies the subject and permission, it goes to the same initialization and editing agreement. Since the connection with the process that has already been launched cannot be used by the subprocess stdio, the delivery of the invitation and the confirmation of the partner are placed in a different connection profile. When adopting the first version, you will decide how far you can call "connect from the tool to DAW".

| Operation of Users. | The necessary contract. | Treated in the draft. |
| --- | --- | --- |
| Choose the tool in DAW. | Installation description, host starting point connection, double-direction capacity lighting | Required candidate for the first edition. |
| Start the tool first and connect to the DAW selected by the user. | One-time local invitations issued by DAW, connections between existing processes, mutual confirmation | You need to decide in the first version. |
| Open the DAW list on the tool. | Any registration of the host, obtaining a list within the users in use, individual connection permits | Check the list of examples you need to use. |

When an invitation is accepted, the connectivity is limited to the local connection of the user and the invitation is replaced only once on the DAW side. The possibility of getting connectivity and the permission to edit the project is a different condition. Delete the invitation at the time the project is closed. Invitations and connectivity information are not stored in the project.

When the tool is opened first, the link is as follows: In order to ensure that third-party DAW and the tool can be implemented separately, it is necessary to share the expressions of temporary connectivity and the delivery of invitations. The initial version does not automatically list the DAW that is being launched and recommends the proposal to target only the DAW that the user has specified.

```mermaid
sequenceDiagram
    actor User as User
    participant Host as Selected DAW
    participant Tool as Running OSTF Tool
    User->>Host: Select a project and Tool and issue an invitation
    User->>Tool: Pass the invitation to the Tool
    Tool->>Host: Open a local connection and present the invitation
    Host->>Host: Check target, expiry and user approval
    Host->>Tool: Declare host features in initialize
    Tool-->>Host: Tool ID, distribution version and runtime capabilities
    Host->>Tool: Request an edit proposal after capability agreement
```

A process claiming an ID after receiving an invitation does not establish the publisher's identity. Platform-specific transport work will verify how to establish a same-user local connection and how to verify the invited distribution. Check the invitation's target project and the current selection separately. The DAW owns Apply and Undo.

Only after the initial success. `propose` I send you. If the response ID does not match, if the frame is finished on the way, if it exceeds the top limit, the connection will be closed. When re-connecting, re-confirm your capabilities and prepare proposals with new choices and project modifications. The tool gives only the input of the selected operations and the instances setup. Access permits obtained by the subprocesses from the OS are managed separately from the range of data transmitted by communication.

At the opening stage of the project, the reference will be resolved from the local candidate list. The initial start requires the user's choice of tools and the host's license to run the distribution. If the local approval is remembered, it is linked to the distribution. When the distribution is updated or replaced, the declared publisher's trust policy or new permission shall apply. By dividing the subprocesses, it sets the boundaries of communication and disabilities, and the access limit to files and networks applies on the OS side.

The outside of the request. `{id, method, params}`The successful response. `{id, status, result}` The proposal.`id` A line of letters within the connection. Initial success. `status` and `ok`. The proposal is successful. `proposal` It is inherent in operation. `result`The resignation. `declined`and failure. `error` Machine to read. `error.code` I return it. Show the minimum initial examples.`transportVersion` In a version of the message exchange,`hostRevisions` and `capabilities.revisions` The editing version of the operating contract. The first four bits of each case are missed.

```jsonl
{"id":"r1","method":"initialize","params":{"transportVersion":1,"hostRevisions":[1],"hostOperations":[{"operation":"edit-note-velocity","target":"note-selection"}],"hostFeatures":["edit-transaction"]}}
{"id":"r1","status":"ok","result":{"transportVersion":1,"toolId":"org.example.velocity-editor","version":"1.2.0","capabilities":{"revisions":[1],"operations":[{"operation":"edit-note-velocity","target":"note-selection","requiredHostFeatures":["edit-transaction"]}]},"settingsSchemas":["velocity-style/1"]}}
```

By agreed operation, one note selected to be transferred to Verosity 60.

```jsonl
{"id":"r2","method":"propose","params":{"request":{"revision":1,"operation":"edit-note-velocity","target":"note-selection","input":[{"noteId":"note.1","before":60}]},"settings":{"schema":"velocity-style/1","value":{"delta":10}}}}
{"id":"r2","status":"proposal","result":[{"noteId":"note.1","before":60,"after":70}]}
```

The upper limit of the frame console is 1 MiB as the initial proposal, and the internal common requirements apply the existing 65,536 byte maximum. If the length is 0, the UTF-8 is false, the duplicate key, the required field of the target method is missing, the receipt error. Initialization 5 seconds, proposal 30 seconds, end 2 seconds as the reference host's initial value, and fix as a method compatibility condition or after testing. The context of input and response is linked to its connection, request ID, operation, selection and project modification on the host side. Implementation capacity can limit static declarations, but it cannot add unannunciated operations or objects or relieve static conditions. Only candidates agree to meet the additional requirements at the time of execution. If you run as Editing Profile, the responses of both sides are limited to revision 1 and call the existing Negotiator. The SDK’s multi-purpose Negosieter remains and chooses the maximum common version, so this limit is done on the profile side.

In the first version, it is proposed to limit unresponse requests in one connection to one. Answers will only be accepted once on the request and will not be saved until the proposal is confirmed by the user. from the inside. `request` The upper limit is tested by the number of UTF-8 bytes of that JSON object on the receiving frame. After re-seriesing and measuring the length, the processing system changes the treatment of the emptiness and scape. The host inserts the byte lines returned by the SDK encoder and the recipient can transfer the cut byte lines to the SDK's perser. Statement of State and Execution Capacity `(operation, target)` Compared after comparing. If the reproduction is permitted, even if the same operation has another obligatory condition, it can result in the only one condition in the existing Negotiator.

The initial requirement. `hostOperations` It represents the operations and objects offered by DAW. The existing SDK host. `ToolCapabilities` When we give it to each group. `requiredHostFeatures: []` The functioning that DAW offers itself. `hostFeatures` Give it as a separate argument. on the tool side. `requiredHostFeatures` Use the static and executed declaration value.

The DAW validates the tool reply before building a preview. At Apply, it checks the selection and project revision again, then applies the edit once. Only the host writes to the project. An uncommitted proposal creates no Undo entry. Undo, Save and reopen after Apply follow the Editing Profile. This connection by itself grants no access to other devices or plugins. If a host sends revision notifications to multiple tools, it declares its Project Sync conformance separately.

In accordance with the static declaration and the execution time declaration, the operating contract version and setup form also allow only restrictions. For instance, the instance is stored. `velocity-style/1` When needed, if the same distribution version does not handle the format when running, the connection will be terminated before sending the settings. If converted to another form, it is treated as a set-up transition.

[Editing Profile Transactions](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md#shared-request-and-edit-transaction) · [Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="プロジェクトとの互換性"></a>
## Project compatibility

to save the reference. `instanceId`、`toolId`Enter the suitability range of the tool version, the required operating contract version, the setup format and the original setup. The edition is in the first edition. `versionRange.exact` fully consistent, or `versionRange.minInclusive`and`versionRange.maxExclusive` It is recommended for areas above or below the lowest limit. 2 methods of mixture and empty range are ⁇  as fraudulent, and the input reference is kept. Projects that require reproductivity can use a complete consistency to record the fingerprints of the version and distribution you have actually used last. On the other PC, you will find a candidate that complies with the search rules. It does not automatically replace the same name with a different ID or non-compatible setting format. The complete path, search point, and local permits of the running file are kept in the DAW side settings.

The form of conservation reference is suggested as follows:`instanceId` It is one-minded within the project, and if you open multiple tools, you can keep the settings each.`requiredOperations` It shows the operations and objects necessary for the reuse of this reference.`settings` It is a set of schema IDs and setting values and keeps them together even while unresolved.

```json
{
  "instanceId": "vocal.velocity",
  "toolId": "org.example.velocity-editor",
  "versionRange": {"minInclusive": "1.2.0", "maxExclusive": "2.0.0"},
  "profileRevision": 1,
  "requiredOperations": [{"operation": "edit-note-velocity", "target": "note-selection"}],
  "settings": {"schema": "velocity-style/1", "value": {"delta": 10}}
}
```

Treat the reference as unresolved when the tool is missing, untrusted or incompatible. Continue song editing, playback and saving where supported, and preserve the unresolved reference and original settings on save. Resolve references when opening the project and launch a tool only when the user chooses to use it. Committed tool edits are stored in Core. Score display and reopen use those saved values.

If the tool is not introduced, DAW can show that the tool ID you are looking for, compatible version conditions, and can scan again after implementation. The original discovery objects are limited to local distribution. It does not make access to the distributor or the installer start from the project opening operation.

`lastUsedVersion` And if you save the fingerprints of the distribution, it will be a record of reproductivity. Differentiate the range that allows a compatible version and the complete consistency that requires a specific version. If the settings cannot be read, they will not be written above in the transition results and retain the execution of the respective instance while keeping the setup original and reference.

The storage site is referred to as a JSON document accompanied by OSTFP from the Manifest, and `.ostf` So we suggest a way to transfer the same reference document as a neighboring file. The documents used in OSTFP shall be adopted after verifying the registration and storage results in the existing reader and the connectivity, change of name and transport rules in the single Core. Until the setup's complete shift is implemented, the responding host will report whether the setup will be lost when writing to that format.

In the first stages of reference implementation, read the above reference JSON as a test fixture and verify that all fields are kept while edited and saved unresolved. The publicly published entries to Core/Manifest will be verified from the stage in which the storage specifications are adopted. The settings values do not include authentication information or local execution permits, and they are managed by host settings for each device.

Keeping and delivering the settings to a different stage. If you cannot verify the format of the saved settings, keep the saved reference and remove it from the start-up object of that instance. The instance that does not save any of the settings is limited to using the default value. `settings` Proposal to ignore. If you try to switch the settings, create a candidate with a copy, save it at the time the user has adopted, and keep the original settings until that time. Although the settings affect the display of the preview, the saved and endow owners continue to be DAW.

<a id="独立した参考実装と適合試験の案"></a>
## Independent reference implementations and proposed conformance tests

The development. `5e5b1c6b8d946eacbaa929e7ef1b1fd4aaffff4b` Build TypeScript SDK in Windows to the standard, comparing the existing Harness `examples/sdk/tools-editing/check.py` I executed it. JavaScript file-like reference hosts and Python SQLite reference hosts were combined without VST3, with 58 sets and a total of 116 host results matched. In the current standard input route, we confirmed that preview cancellation and application, storage and re-read, and other editions enter between Undo and Undo. The stored evidence, including SQLite checkpoints, also matched all 58 sets without re-starting both hosts. [Procedure in CI.](../../../../.github/workflows/sdk-distribution.yml)

The development. `287309a3f7b9d0f6edfecf53bbce53993e46ce6c` However, the following existing harnesses were run again on Windows, with 58 groups and 116 host results matched. We tested six JSON examples and nine local links in this article, and also confirmed that from the pre-start description and initialization requirements of the examples, TypeScript and Python SDK generate the same 115 byte Editing Profile proposal requirements. This exam is recorded as a comparison result of the existing Editing Profile pathways.

The existing SDK distribution CI also tested the Preview of Editing Profile by standard input output on Linux and macOS. The findings and arrangements of the test can be verified separately by the following reference implementation. The introduction to the standard path by the real machine installers and the independent third-party DAW storage/Undo will be verified individually.

| Objective | Controlled by developing. |
| --- | --- |
| Discover and Choice. | Read the description of the temporary route and select a candidate from the stored ID and version conditions, the capacity of the host.[Exploration and choice tests.](../../../../examples/sdk/tools-editing/test_select_discovered_tool.py) |
| From connection to editing. | JavaScript and Python reference hosts connect to the tool with a framework stdio, and in Core and OSTFP try Preview, Apply, Reopen, and Undo.[Connection and Editing Testing.](../../../../examples/sdk/tools-editing/test_draft_stdio.py) |
| If the tool is not found. | Save and re-read the single Core and neighboring reference documents. There are examples that read the existing references within OSTFP and examples that refuse to write the test. The preservation terms of the accompanying document shall remain at the point of view at the time of adoption.[Keep the test reference.](../../../../examples/sdk/tools-editing/test_saved_reference_persistence.py) |

Repeat the current comparison from the routes of the repository.

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --require-undo-conflict
```

Install the same test tool and description in the test user layout. JavaScript file reference host and Python SQLite reference host implement search and start independently and re-use common requests, answers and expectations from current fixture. The logic of the tool. `tool.mjs` Transplant the fixture and make it possible to start from the installed entry point. The same built-in tool will be delivered to both hosts on each OS without a distinction to determine the host name. The search tests of each OS use temporary routes and do not depend on the real system settings or administrator permissions. OSTF Studio, VST3 hosts and audio devices do not depend on Windows, macOS and Linux.

The records of the matching tests include the host and tool version used, OS and CPU, search ranking and diagnosis for each candidate, scan time and after selection starts number, agreed operating contracts, operations and objects, pre-view and after application, re-read, and after-Undo scores, and the number of Undo points at each time. Make the scan test, connection test, and Editing Profile test can be carried out individually. If only the connection is successful, you can leave records so that the difference between the candidate choice and the save result can be separated.

At the least exam, see. `org.example.velocity-editor` Set up the above version range. compatible with the user area. `1.2.0`Compatible with the system area. `1.3.0` Uncompatible version. `2.0.0` to put it. Both hosts are starting at 0. `1.2.0` to detect it. Connect after choosing and suggest 70 to the note of velocity 60. The storage value during the preview is 60, after confirmation, storage and reopen is 70 and after endowing is 60. Furthermore, remove all the packages, re-read and save, and make sure that the notes and save references are ⁇ ined. The existing comparisons of Harness. `check.py`. The case confirmed by the reference implementation and the expectations for the exam by the way proposed here. [The current comparison of Harness.](../../../../examples/sdk/tools-editing/check.py)

60 to 70 of this exam, a new reference tool is set to save. `delta: 10` The expectations to be accepted and verified. The existing. `tool.mjs` The normal case reduces the velocity 10. The current code will reuse the form of the proposal and the comparative procedure. The test report leaves the host's start-up number after the connection, the selected version, static and run-time capacity, preview storage values, confirmation after and endow storage values.

| Examination | Conditions of Acceptance |
| --- | --- |
| Discovery and priority. | Repeat three layout rankings, additional advance, parallel introduced versions, duplicate and competition, and the hosts of both sides choose the same candidate. The number starts before scanning is 0. |
| Environment and Pass. | Except for the OS and CPU to launch different candidates, relative references outside the package, and links outside the package from the candidate. The relative XDG search is ignored. |
| Meeting and agreement. | Get the same ID and version during running and agree on the necessary features with revision 1. Rejection of only appearance responding candidates, unknown connectivity versions, incompatibility of ability during execution |
| Independent implementation by DAW. | Both sides run the same tool running files. Compare the operating requirements set by each host with the proposals received, and make sure that the DAW name and internal track number do not depend on the connection or proposal results. |
| Edited | `edit-note-velocity`、`split-notes`、`edit-scale` Try it with Core and OSTFP. After the preview, the original file and the Undo number match, and the same musical result in confirmation and storage, the same result in reopen, and returns to the original content in Undo. Unrecorded documents and materials will also be accessed. |
| Unusual system. | Non-introduced, misleading, cutting, withdrawal, revision competition, out-of-optional proposals, the re-sending of the same requirement does not occur partial application or additional Undo. Uninstalled or preserved can be restored. |
| The boundaries of communication. | If one message is divided into multiple readings, it is also read as a complete frame. 0 bytes, exceeding the top limit, end in the way, erroneous request ID, false JSON refuses before editing, and after the end of communication, the project and the Undo number match. |
| Updated and reinstalled. | The introduction version will not be detected and a new version will appear in the scan after the update. If the distribution has been replaced after the selection, the start will be retained until reapproval. Replacing it to another search route will resolve it with the same ID and compatibility conditions, and you can read the settings back without absolute pass. |
| The scan collection. | Even if some scans for VST3, AU, CLAP fail, you can get an OSTF Tools description and diagnosis. The OSTF Tools side's unlawful description will not lose the candidate for native plugins or other tools. |
| The independent DAW. | After the above, third-party DAW’s actual project, storage processing, and endo stack will be checked. Difference between the results of the reference host and the results of the DAW. |

To compare the implementation of the exploration rules, add the following verification vector to the minimum examples above. The version of the table is the same. `toolId` and have an environment. The number of starts immediately after scanning in each vector is 0.

| User standard | Additionally registered. | system standard. | Conservation and expectation results. |
| --- | --- | --- | --- |
| `1.2.0` | `1.4.0` | `1.3.0` | `[1.2.0, 2.0.0)` The user standard. `1.2.0` |
| `2.0.0` | I first registered. `1.2.1`after that. `1.4.0` | `1.3.0` | In the same range, you have previously registered. `1.2.1` |
| `1.2.0+build.1` | No | `1.2.0+build.2` | Competition in the same range. completely consistent. `1.2.0+build.2` Choose a system standard candidate. |
| `1.3.0-rc.1` | No | `1.2.0` | in the same range. `1.2.0`. Completely consistent. `1.3.0-rc.1` Choose a user standard candidate. |

To verify the boundaries of distribution and settings, the following case will also be tested by both hosts in the same procedure.

| Conditions | The results I expect. |
| --- | --- |
| Transfer the same tool to a different PC equivalent search route. | Just copy the score and reference document to solve the same ID and settings. Copy permits are not transferred. |
| The chosen tool cannot handle the form of storage settings when running. | It ends without sending the settings and keeps the reference and settings. |
| Before the start. `edit-transaction` It is necessary, but the declaration is ignored. | It does not agree with the static declaration. |
| The same operations and objects will be declared double under other obligatory conditions. | Declaration of unlawful ability, not to start editing under any conditions. |
| After the preview display, another operation changes the project. | The application of the old proposal fails. A new project amendment is ⁇ ined and the proposal's Endo will not increase. |
| Once one tool is opened, another start candidate of the same package will be available. | Do not send the current proposals back to another process and start a new connection with the user's choice. |

<a id="採択前に判断する点"></a>
## Decisions before adoption

1. **Distribution and trust.**. Windows Common Area is a candidate for the initial version of ProgramData that can be updated only by administrators, and also confirms the need to set the run files into Program Files. The initial version uses the host's local approval and OS testing, and the adoption of the common signature form is decided after trying independent distribution in each OS. The comparison subject of identity determines how far it can include the same-packed library and default settings in addition to the running files.
2. **Transplantable preservation.**. OSTFP's accompanying document types and how to stabilely link single-core adjacent documents. Keep the original setup as a JSON value or as a byte line. The settings shift is clearly indicated as user operation and the proposal to leave the old settings until reversibility can be verified.
3. **Connection and compatibility.**. The initial version recommends a local stdio one method of the DAW starting point and a consecutive version range. If there is a requirement to connect to the DAW that has been launched at the tool starting point, the detection and connection permits will be added as another contract. Choose if multiple DAWs are launched at the same time, identify the project permitted to accept, determine the deadline and cancellation of the invitation. The network connections and the collection of versions shall be judged after the necessary interoperability examples.
4. **Public conditions for the exam.**. The specification exam by independent reference host is the condition of the draft modification and the condition to show the response to third-party DAW is the proposal to add the preservation/Undo exam in the actual DAW.

At the time of adoption, use the existing exploration, connection and editing tests to verify insufficient qualifying conditions for the above comparative vector. Third-party DAW observes real storage and undeo. If the tool includes the starting point in the original version, it will be an additional approval requirement from the DAW selected by the user and the invitation to the project to the same Preview, Confirmation and Endo.
