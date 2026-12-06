# OSTF 6.0.0 · OSTF SDK 0.1.0

[![English](../../../../images/nav/lang-en.svg)](OSTF-6.0.0-SDK-0.1.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/OSTF-6.0.0-SDK-0.1.0.md)



Open Song Timeline Format 6.0.0 pairs Core 6.0.0 with OSTFP Manifest 2.0.0. It incorporates the 19 format families of the pinned 5.4.0 written specification. The product-independent TypeScript/JavaScript and Python SDKs are versioned separately. Both provide scoped reading, byte preservation, asset resolution, editing, validation and conversion for supported documents.

Release the standard of OSTF 6.0.0 and multi-SDK 0.1.0. The range of responses for the original retention, asset solution, editing and conversion can be checked by each operation. C++ and Rust are a source preview. Additional DSP processing, advanced audio editing, external engine co-operation, and any OSTF Tools interoperation between real products are subject to continuous development.

<a id="download-and-use--配布物の使い方"></a>
## Download and use · Distribution

| Asset | Contents and entry point |
|---|---|
| `OSTF-6.0.0-specification.zip` | Offline specification, 18 schemas, field references and pinned baseline. Extract the ZIP and open `reference/index.html`. The catalog identifies each schema by URI and SHA-256. |
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | Manuals, examples, full source, tests, and C++/Rust previews in `sdk/cpp/` and `sdk/rust/`. Open `FILE_INDEX.md`. Run `python tools/bootstrap_baseline.py` to expand the incorporated 5.4 references. |
| `ostf-sdk-development-0.1.0.tgz` | TypeScript/JavaScript SDK for Node.js 22 or later. Install from the downloaded file in your application directory. |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | Python SDK for Python 3.11 or later. Install from the downloaded file in a virtual environment. |
| `SHA256SUMS.txt` | SHA-256 hashes for the four named archives above. With the files in one directory, run `sha256sum -c SHA256SUMS.txt`. On PowerShell, use `Get-FileHash -Algorithm SHA256 <file>` and compare the hash for that filename. |

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

The GitHub release assets are the distribution channel for this edition. npm and PyPI registry publication is a separate step. GitHub also generates a source archive from the tag. The checksum manifest covers the four named release archives.

<a id="provenance--検証範囲"></a>
## Provenance · Verification range

The version tags `ostf-v6.0.0` and `sdk-v0.1.0` identify the verified source commit `d64393976ac76e5874f2ac4789f5e077de8994b3`. This release issues the specification and schema bindings from that commit. Preparation labels inside the archived sources record their state at verification. The published SDK packages and source ZIP retain the exact bytes from the readiness record. The specification ZIP packages the verified offline catalog and its files.

The source suites passed 76 TypeScript tests and 66 Python tests. Isolated npm and wheel installations passed on Windows Server 2022, Ubuntu 24.04 and macOS 15. C++ and Rust previews passed their checks on Ubuntu and macOS. The SDK scope records the supported operations and limits. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220) · [Verified source](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/d64393976ac76e5874f2ac4789f5e077de8994b3) · [API reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/API_REFERENCE.md) · [SDK scope](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/SCOPE.json)
