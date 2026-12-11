# Install the OSTF SDK

[Choose between Lite, Core, OSTFP and OSTF Tools](../../OVERVIEW.md)

[![English](../../images/nav/lang-en.svg)](../en/start.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/start.md) [![Español](../../images/nav/lang-es.svg)](../es/start.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/start.md)

[Choose an SDK for your app and try the C++ and Rust examples](../../OVERVIEW.md#choose-sdk)

Choose Node.js (JavaScript or TypeScript) or Python, install SDK 0.13.0, then check the version of the installed package.

[Choose a package](#download) · [Node.js](#node) · [Python](#python) · [Choose a feature](#choose) · [Build with Codex or Claude Code](build.md)

<a name="download"></a>

## Download the SDK package

![The .tgz for Node.js and the .whl for Python. Choose the package for your runtime.](../../images/onboarding/assets-en.svg)

Open the folder for your application, or create an empty folder such as `ostf-lab` to try the SDK. Download the package for your language from the table below into that folder and open a terminal there. Leave the archive packed.

| Runtime | File to download from Assets |
| --- | --- |
| Node.js 22+ | [`ostf-sdk-development-0.13.0.tgz`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.13.0/ostf-sdk-development-0.13.0.tgz) |
| Python 3.11+ | [`ostf_sdk_development-0.13.0-py3-none-any.whl`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.13.0/ostf_sdk_development-0.13.0-py3-none-any.whl) |

If you need a runtime, install the one for your chosen language. On Windows, if `py` is unavailable and `python --version` is 3.11 or later, use `python -m venv .venv` for the first Python command. [Node.js](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/)

[Release assets](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.0)

To check the download, compare its hash with the matching filename in the release’s [SHA256SUMS.txt](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.13.0/SHA256SUMS.txt). Use `Get-FileHash FILENAME` on Windows, `shasum -a 256 FILENAME` on macOS or `sha256sum FILENAME` on Linux.

<a name="node"></a>

## Node.js (JavaScript and TypeScript)

Check that `node --version` is 22 or later. Run these commands in the new folder. If your application already has a `package.json`, start on the second line. On Windows, use `npm.cmd` if PowerShell cannot launch `npm`.

```sh
npm init -y
npm install --offline ./ostf-sdk-development-0.13.0.tgz
node --input-type=module -e "import {SDK_VERSION} from 'ostf-sdk-development'; console.log(SDK_VERSION)"
```

<a name="python"></a>

## Python

Use Python 3.11 or later. Create a virtual environment in your folder and use its interpreter for both installation and execution. These commands work without activating the environment.

**Windows · PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ./ostf_sdk_development-0.13.0-py3-none-any.whl
.\.venv\Scripts\python.exe -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./ostf_sdk_development-0.13.0-py3-none-any.whl
.venv/bin/python -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

## Confirm the installation

![Recorded package installs and SDK version checks for Node.js and Python, both showing 0.6.0.](../../images/onboarding/install-output.svg)

Installation example from SDK 0.6.0. The version check for this guide should display 0.13.0.

The last command imports the SDK. When it prints `0.13.0`, installation is complete.

[Optional exercise: read a four-bar chord chart](score.md#first-chart)

### If a step fails

- **File not found.** Check the package filename and the path in your install command.
- **Import fails.** Run the Node.js version check in the folder where you installed the package. For Python, use the same `.venv` interpreter that installed the wheel.

<a name="choose"></a>

## Choose one feature for your app

![From a mood to a song others can work on](../../images/onboarding/routes-en.svg)

Daybreak is a hand-authored example of a whole-song candidate. Share just its chord chart, let another musician change the fourth bar of bass, and deliver the chosen take to a remote player.

Each task opens an illustrated use case and its implementation diagram. The last column gives a first acceptance check for that feature.

| What to build | First input or operation | What to check |
| --- | --- | --- |
| [Lite chord reader](score.md#lite) | `sections[].chords` | Four bars display Am, F, C, G. |
| [Share harmony and song form](score.md#harmony) | Sections, starts and chord durations | Piano and guitar can choose different voicings and still change chord at the same tick. |
| [Handoff to a vocal editor](score.md#handoff) | Lyric units and IPA aligned with note IDs | The C4 for あ starts at 2.500 s and lasts 625 ms. |
| [Distributed session](sessions.md#session) | Score identity, accepted events and host clock | Resending an assignment after reconnecting applies it once. The host supplies clock synchronization. |
| [Co-editing](sessions.md#coedit) | Two proposals from one base, current revision and receipt | Keep the committed take and present the other as a conflict for review. |
| [Cloud DAW](sessions.md#cloud) | Authorized byte ranges and whole-asset SHA-256 | Fetch the second half first and reopen the same asset after verification. |
| [Automatic improvisation](sessions.md#adlib) | Current chord and remaining beats | The G fill ends inside its bar. The original chart survives playback. |
| [AI arrangement of one part](sessions.md#arrange) | Base, track, interval and an external generator’s candidate | Audition just bar four of the bass while keeping the singer and other bars. |
| [Compose from a mood](sessions.md#compose) | One brief, external composition engine, whole-song candidate | A Score can be edited by section, harmony and melody. Audio can be auditioned as a recording. |
| [Retune one note of a chord](audio.md#pitch) | Polyphonic analysis, isolated target and pitch offset | Raise E by a semitone. Listen for leakage into C and G and changes to the attack. |
| [Remove an unwanted sound and repair the gap](audio.md#repair) | Source interval, left/right context and replacement | Audition clicks at the joins and check that intended consonants survive. |
| [Estimate instrument stems](audio.md#stems) | One mix, an external separator and its estimated stems | Solo each instrument and listen to the residual for bleed. |
| [Control five vocal components](audio.md#timbre) | Pitch, harmonics, formants, consonants and breath | Vary one control and compare the target interval and timbre. |
| [Stretch with stable pitch and attack](audio.md#warp) | Source frames, protected boundaries and sustain | A 440 Hz tone lasts 0.75 s instead of 0.5 s. Compare the unchanged edge samples. |
| [Synthesize natural singing](audio.md#singing) | Lyrics, pitch, pronunciation, dynamics and expression sent to a voice engine | Audition timing, diction and phrase-tail breaths using the actual voice. |

Each recipe identifies what you can audition. Rendering an exchanged plan requires a compatible engine. The chord, repair and vocal listening exercises use synthetic signals.
