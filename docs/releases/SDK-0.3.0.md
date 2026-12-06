# OSTF SDK 0.3.0

[![English](../images/nav/lang-en.svg)](../read/en/docs/releases/SDK-0.3.0.md) [![日本語](../images/nav/lang-ja.svg)](../read/ja/docs/releases/SDK-0.3.0.md) [![Español](../images/nav/lang-es.svg)](../read/es/docs/releases/SDK-0.3.0.md) [![简体中文](../images/nav/lang-zh.svg)](../read/zh/docs/releases/SDK-0.3.0.md)

Select notes in a standalone Core 6.0.0 score across tracks, or narrow the search to one track and clip. The TypeScript/JavaScript and Python APIs return complete gates for notes overlapping the source-tick selection, including sound-slot notes and the saved active Comp. Live performance routes and separate Clip Choices remain outside this query.

全公開APIをTypeScript・JavaScript・Python・C++・Rust別に索引化しました。各項目の図から入力・結果を確認でき、宣言、公開メンバー、関連する使用例に進めます。C++・Rustはプレビューです。規格はOSTF 6.0.0です。

- [Illustrated API reference / 言語別API図解](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.3.0/sdk/reference/README.md)
- [Core score and two runnable examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.3.0/examples/sdk/core-note-window)
- Node.js 22+ — install the downloaded archive with `npm install --offline ./ostf-sdk-development-0.3.0.tgz`.
- Python 3.11+ — install the downloaded wheel with `python -m pip install --no-index ./ostf_sdk_development-0.3.0-py3-none-any.whl`.
- The source ZIP includes the specification, SDKs, diagrams, examples and tests. Match its commit suffix to the verification JSON and compare downloaded files to `SHA256SUMS.txt`.

Performance-order note queries, broader DSP, advanced audio edits and external-engine integration remain under development. Packages are distributed on GitHub Releases.
