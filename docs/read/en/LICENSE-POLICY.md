# License scopes

[![English](../../images/nav/lang-en.svg)](LICENSE-POLICY.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/LICENSE-POLICY.md) [![Español](../../images/nav/lang-es.svg)](../es/LICENSE-POLICY.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/LICENSE-POLICY.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../LICENSE-POLICY.md)


The license texts in `LICENSE` and `LICENSE-CODE` are preserved from the OSTF 5.4.0 release. No third-party or inherited license is replaced by this starter.

| Material | License scope |
|---|---|
| Original OSTF specification drafts, schema/registry declarations, manuals and specification examples | CC0 1.0, as provided in `LICENSE` |
| Original TypeScript/Python SDK scaffold, code examples/tests, project configuration and Python authoring/packaging tools | MIT, as provided in `LICENSE-CODE` |
| Unicode 15.0.0 derived data in both SDKs | Both packages ship Unicode License V3. [Unicode data notice](../../../sdk/python/UNICODE-LICENSE) |
| XML parser used by the TypeScript/JavaScript SDK | The npm SDK depends on saxes, which uses xmlchars. The npm archive includes both notices. [Third-party notices](../../../sdk/typescript/THIRD-PARTY-NOTICES) |
| Instrument DSP Keys C++ headers, example setup, programs and tests | MIT, see [license](../../../sdk/instrument-dsp/LICENSE) |
| Portable DSP standalone C++ library, code examples and tests | MIT, with a copy of `LICENSE-CODE` shipped as `sdk/portable-dsp/LICENSE` |
| Optional CLAP example dependency | The official CLAP 1.2.7 headers are obtained separately and retain the [upstream MIT license](https://github.com/free-audio/clap/blob/1.2.7/LICENSE). The source tree does not bundle the headers. |
| Root guidance/prompts and development instructions | CC0 1.0 |
| Exact baseline archive and its contents | Their original included licenses and notices, unchanged |
| External standard/toolchain/OpenAI documentation | Linked for reference; no ownership or relicensing claimed |
| Future external dependencies, plugins, models, audio assets or contributor code | Their applicable licenses; review and retain notices when actually added |

The SDK package names in the starter are development identifiers, not proof that a package-registry name is available or reserved. The source archive does not bundle third-party package installations, model weights or commercial plugin code. A public graph or adapter does not grant a license to an external engine.

Source-code comments may identify `SPDX-License-Identifier: MIT`; authored normative documents may identify CC0. Future additions must preserve the relevant boundaries rather than applying a root license indiscriminately to inherited or external material.
