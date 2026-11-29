# Build a chord tool with Codex or Claude Code

[![English](../../images/nav/lang-en.svg)](../en/build.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/build.md) [![Español](../../images/nav/lang-es.svg)](../es/build.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/build.md)

Help a player find the bar to rehearse. Build a reader that shows the start and end of each chord. Choose either assistant and use the same input, installed SDK and acceptance checks.

[Work with Codex](#codex) · [Work with Claude Code](#claude) · [A task you can paste](#task) · [Check it from your own terminal](#check)

## Prepare your project

Finish the installation exercise and check that `ostf-lab` prints four chord rows. Save the two references below in that folder as `API_REFERENCE.md` and `SCOPE.json`. The assistant can now inspect the actual APIs and supported operations locally.

[SDK installation exercise](start.md) · [API reference](../../../sdk/API_REFERENCE.md) · [SDK scope](../../../sdk/SCOPE.json)

<a name="codex"></a>

## Work with Codex

![Start Codex in ostf-lab, point it to the released API and Lite chart, and request a reader that includes each end tick.](../../images/onboarding/codex-en.svg)

Open a terminal in `ostf-lab` and run the command below. Follow the first-run sign-in prompts. Give it the task below. When reviewing the change, locate where the program reads the file argument and computes the end tick from `start + duration`. [Official Codex CLI setup and launch](https://developers.openai.com/codex/cli/)

```sh
codex
```

[A task you can paste](#task)

<a name="claude"></a>

## Work with Claude Code

![Start Claude Code in the project, ask it to extend the chart reader and compare a copy with a different final chord.](../../images/onboarding/claude-en.svg)

In the `ostf-lab` terminal, run the command below and follow the first-run sign-in prompts. Paste the same task. After reviewing the edit, ask “Run the same command on a copy with the last G changed to Dm and show the line that changed.” [Official Claude Code setup and launch](https://code.claude.com/docs/en/quickstart)

```sh
claude
```

<a name="task"></a>

## A task you can paste

> Read the local API_REFERENCE.md, SCOPE.json and chart example. Use the installed OSTF SDK 0.1.0 in the same language. Keep the example and create rehearsal.mjs or rehearsal.py. Take a Lite 1.0.0 file as an argument and expand it with the SDK. Print one line per chord as “[start,end) label” in song ticks. Keep the example limits of 65536 bytes and 128 events. Treat the input as read-only. Run three cases: four-bars.ostfl.json, a copy with the last G changed to Dm, and invalid input. Report the changed files, commands, stdout and exit codes.

<a name="check"></a>

## Check it from your own terminal

Run the command for the language you chose. The right edge of `[start,end)` is where the chord ends. This fixture uses 960 ticks per quarter note, giving 3840 ticks per 4/4 bar.

**Node.js**

```sh
node rehearsal.mjs four-bars.ostfl.json
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe rehearsal.py four-bars.ostfl.json
```

**Python · macOS / Linux**

```sh
.venv/bin/python rehearsal.py four-bars.ostfl.json
```

```text
[0,3840) Am
[3840,7680) F
[7680,11520) C
[11520,15360) G
```

<details>
<summary>Compare with a reference change</summary>

In the rehearsal copy, replace the single output statement inside the loop with the line for your language.

```js
console.log(`[${chord.start},${chord.start + chord.duration}) ${chord.label}`);
```

```python
print(f"[{chord['start']},{chord['start'] + chord['duration']}) {chord['label']}")
```

</details>

| Input | Expected result |
| --- | --- |
| Original four bars | The four rows below. Input bytes stay identical. |
| A copy with `sections[0].chords[3]` set to `Dm` | Only the last line changes to `[11520,15360) Dm`. |
| A JSON file containing only `{}` | An error and a nonzero exit code. |

This reader can supply a chord display in a third-party DAW or plug-in. To add a performance or audio feature, choose its data contract and listening example next.

[Choose an illustrated implementation](start.md#choose) · [Listen to the A/B examples](workshop.md) · [DAW and VST3 development guide (Japanese)](../../AI_DEVELOPMENT_GUIDE.ja.md)
