<a id="open-song-timeline-format-sdk-for-python"></a>
# OSTF SDK for Python

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/python/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/python/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/python/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/python/README.md)



[Read recorded MIDI control points](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Phoneme timing](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window)

[Illustrated language reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/reference/python/README.md)

The Python SDK **0.6.0** is available as a wheel on GitHub Releases. It reads Core Scores and OSTFP packages, retains original bytes, and provides scoped editing, validation and conversion. Runtime operations use the Python standard library. [Download SDK 0.6.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [Specification and SDK scope](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0)

To display repeated bars in performance order, call `read_core_visit_note_window`. Each result keeps its source note and the gate heard on that pass. [Worked example](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0/examples/sdk/visit-note-window) A track can now explicitly rest on just one pass. [Per-track example](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#visit-parts)

## Install and inspect the local wheel

Use a project virtual environment with Python 3.11 or later. Install the downloaded wheel.

```sh
python -m pip install --no-index ./ostf_sdk_development-0.6.0-py3-none-any.whl
```

If you are testing a 0.10.0 candidate archive from this checkout, use the filename of that archive in the install command. The installed SDK reports 0.10.0 and advertises serial-dsp-tanh. The download link above opens the published SDK 0.6.0.

The following example lists the offers declared by the installed binding.

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

Use `ostf-validate --auto-core song.ostf` to validate a standalone score. The JSON report identifies the executed checks. The SDK also provides `ostf-convert` and `ostf-lite`. Each operation has its own supported inputs, budgets and diagnostics. [API reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="lite変換"></a>
### a little conversion.

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

In the conversion and report, specify a new file name. If you can't perform a rigorous cutting, you can check the items rejected in the report. The maximum limit to be used. `--max-input-bytes`、`--max-output-bytes`、`--max-events` is .

## Develop from source

At the repository root run `python tools/bootstrap_baseline.py`, then `python -m unittest discover -s sdk/python/tests`. To use the source binding in a virtual environment, run `python -m pip install -e sdk/python`. The build backend is pinned to setuptools 77.0.3.

The SDK is under the MIT license. See `LICENSE` and `UNICODE-LICENSE` for the included notices.

[SDK 0.2.0 note-window example and piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#note-window)
