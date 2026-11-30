<a id="ai開発ツールでostf対応dawostf-toolsを作る"></a>
# Build DAWs and OSTF Tools with coding assistants

[![English](../../../images/nav/lang-en.svg)](AI_DEVELOPMENT_GUIDE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/AI_DEVELOPMENT_GUIDE.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../AI_DEVELOPMENT_GUIDE.ja.md)



It is a codex and Claude code. For DAW and tool development examples, see the same OSTF repository specifications, SDKs, samples, and conformity tests. OSTF Tools’ host-to-plugin codes are also managed by the SDK in this repository.

**OSTF 6.0.0／SDK 0.1.0** You can use it from GitHub Releases. First, open the 4 bar score and check the API and output you use. [Images with the installation procedure.](../../../guides/en/start.md) · [Codex and Claude Code.](../../../guides/en/build.md)

<a id="1-作りたいものを選ぶ"></a>
## Choose what you want to make.

| The purpose | What to make first. | The first verification. |
|---|---|---|
| OSTF supported by DAW Editor | Open the core and display PPQ, Track, and Note. Then read the OSTFP score and local asset. | Open the fixed 5.4.0 case. Make sure that the original work is consistent with the unedited time storage. |
| OSTF Tools Hosted | View the common IID of VST3 for the test and negotiate the velocity operation for the option Note. | Verify the discovery of the corresponding tools, except when necessary functional failure, and verify the changes received. |
| OSTF Tools Plugin | The C++ exam example of SDK returns the velocity proposal in select Note to the starting point. | Try finding and getting suggestions in the minimum Windows Host and make sure that no not-selected notes change after saving. |

DAW’s audio engines, play, screen, and Undo are implemented on the app side. The scope of OSTF SDK use is the reading and testing of files, preparation of editing candidates, host and tool contract. [The SDK range.](SDK_COVERAGE_PLAN.md) · [The OSTF Tools](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<a id="2-ソースから始める"></a>
## Start with the source.

1. Open the work-to-work repositories with AI development tools and check the project guidelines and the OSTF's revision to use.
2. Prepare the TypeScript or Python in the SDK Developer Manual steps and run Core readings. If you're creating VST3, build an anonymous module and a minimum host in the C++ procedure.
3. Leave the commands executed, SDK versions, the file format of the subject, and the verified results in the work record.

[SDK Developer Manual](../sdk/DEVELOPER_GUIDE.ja.md) · [The SDK sample](../../../../examples/sdk) · [Building and testing of C++ VST3](../sdk/cpp/README.md)

<a id="3-ai開発ツールに渡す作業依頼の例"></a>
## Three . Examples of work requests for AI development tools.

First, passing the target, input files, and compliance conditions will make it easier to match the implementation and verification range. Please adjust the following text to your target project.

<a id="dawエディターの場合"></a>
### In the case of DAW Editor.

> Check the OSTF version and SDK commitments you are using and read the guidelines for the target project, the OSTF response range, and the SDK API reference. First, open the fixed 5.4.0 Core and display PPQ, Track, and Note. Then see the score from OSTFP and check the references to the local asset. For reading and unedited storage, register the sample used and the SHA-256 matching results.

<a id="ostf-toolsの場合"></a>
### The OSTF Tools.

> Read the OSTF Tools Proposal and C++ SDK Anonymous VST3 cases. Add 10 to the velocity in the select note and create a tool to set the upper limit to 127. Keep the Notes with velocity unset, and include only the Notes that change the value in a clear suggestion. Check the IID discovery and proposal in the minimum host and check the original values and choices on the host side and then save them. After re-download, make sure that the value of the notes outside the choice is the same.

The above velocity processing is a behavior for teaching materials. Modification, sustainability and endowment are the responsibility of the host. [SDK API Reference](../sdk/API_REFERENCE.md)

<a id="実装を試す"></a>
## Try the implementation.

In Codex or Claude Code, you can create a tool to display the start and end Tick of the same Lite spectator. The practice has three cases of request, original score, modified copy and false input and expected results. [The AI Development Exercise.](../../../guides/en/build.md) · [Other purposes of implementation and verification](../../../guides/en/start.md#choose)
