# OSTF SDK 0.3.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.3.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.3.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.3.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.3.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.3.0.md)



Select notes in a standalone Core 6.0.0 score across tracks, or narrow the search to one track and clip. The TypeScript/JavaScript and Python APIs return complete gates for notes overlapping the source-tick selection, including sound-slot notes and the saved active Comp. Live performance routes and separate Clip Choices remain outside this query.

All public APIs are indexed by TypeScript, JavaScript, Python, C++ and Rust. Each entry’s diagram shows its inputs and results and links lead to the declaration, public members and related examples. C++ and Rust are previews. The specification is OSTF 6.0.0.

- [Illustrated API reference/Language API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.3.0/sdk/reference/README.md)
- [Core score and two runnable examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.3.0/examples/sdk/core-note-window)
- Node.js 22+ — install the downloaded archive with `npm install --offline ./ostf-sdk-development-0.3.0.tgz`.
- Python 3.11+ — install the downloaded wheel with `python -m pip install --no-index ./ostf_sdk_development-0.3.0-py3-none-any.whl`.
- The source ZIP includes the specification, SDKs, diagrams, examples and tests. Match its commit suffix to the verification JSON and compare downloaded files to `SHA256SUMS.txt`.

Performance-order note queries, broader DSP, advanced audio edits and external-engine integration remain under development. Packages are distributed on GitHub Releases.
