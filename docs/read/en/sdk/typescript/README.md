<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# OSTF SDK for TypeScript and JavaScript

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/typescript/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/typescript/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/typescript/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/typescript/README.md)



[Read recorded MIDI control points](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Phoneme timing](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.14.0/docs/guides/en/score.md#lyric-window)

[Illustrated language reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.14.0/sdk/reference/typescript/README.md)

The Node.js SDK **0.14.0** is distributed as an npm tarball through GitHub Releases. It reads Core Scores and OSTFP packages, retains original bytes, and provides scoped editing, validation and conversion. A host can query the running SDK for its supported Lite, Expression, Portable DSP and Reproducibility operations. [Download SDK 0.14.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [Specification and SDK scope](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.14.0)

To display repeated bars in performance order, call `readCoreVisitNoteWindow`. Each result keeps its source note and the gate heard on that pass. [Worked example](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.14.0/examples/sdk/visit-note-window) A track can now explicitly rest on just one pass. [Per-track example](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.14.0/docs/guides/en/score.md#visit-parts)

## Install and inspect the local package

From your application directory, install the downloaded archive. npm fetches the MusicXML parser dependencies if they are absent from the local cache.

```sh
npm install ./ostf-sdk-development-0.14.0.tgz
```

To test a package built from develop, use its actual filename in the installation command. Read the installed SDK version and offers with the example below. The download link above opens the published release.

Run this example as an ES module. It prints the SDK version and the offer IDs declared by the installed binding.

```js
import { SDK_VERSION, describeCapabilities } from "ostf-sdk-development";

const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
console.log(SDK_VERSION, profile.offers.map(offer => offer.id));
```

To validate a standalone score, run `npx --no-install ostf-validate --auto-core song.ostf`. The JSON report identifies the executed checks. Each edit or conversion has its own supported inputs, budgets and diagnostics. The TypeScript declarations are included in the archive. [API reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

## Build from source

At the repository root, run `python tools/bootstrap_baseline.py` to prepare the fixed test inputs. In `sdk/typescript`, run `npm ci`, `npm run typecheck`, `npm run build` and `npm test`. The lockfile pins TypeScript 5.9.3. The package targets Node.js 22 and later. The optional SQLite store requires a runtime with `node:sqlite`. Browser execution is unverified.

The SDK is under the MIT license. See `LICENSE` and `UNICODE-LICENSE` for the included notices.

[SDK 0.2.0 note-window example and piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.14.0/docs/guides/en/score.md#note-window)
