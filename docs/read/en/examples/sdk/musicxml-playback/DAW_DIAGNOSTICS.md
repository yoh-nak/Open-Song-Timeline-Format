# Diagnose an OSTF capture from a DAW

[![English](../../../../../images/nav/lang-en.svg)](DAW_DIAGNOSTICS.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)



Use this guide to check whether a DAW adapter saved the correct OSTFP checkpoint, preserved the source recordings, and exported audio at the expected positions. The six sample captures use synthetic data and can run offline.

<a id="diagnostic-fixture"></a>

## Run the six sample captures

Run the commands from the repository root with the checkout's Python SDK available. In an activated virtual environment, use the editable install below.

```sh
python -m pip install -e sdk/python
python tools/bootstrap_baseline.py
```

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
```

The first command creates six 12 kHz cases, each with a single deliberate defect. The second command compares the verifier's exit status and JSON against `expectations.json` and reports all cases together. A successful fixture check means the verifier detected every deliberate defect.

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --check
```

The 48 kHz fixture exercises the same six diagnostics. In its wrong-rate case, the verifier expects 48 kHz and observes 12 kHz. The JSON report identifies the tested sample rate.

| Capture defect | Expected code | What to inspect |
| --- | --- | --- |
| Missing stem | `capture-files-missing` | The paths in `missingFiles` |
| Wrong sample rate | `wav-format-mismatch` | The audio format in `expected` and `observed` |
| Incorrect OSTFP checkpoint | `archive-state-mismatch` | The failed `stage` and `part` |
| Stale Undo revision | `save-trace-mismatch` | The failed `step` and `field` |
| Reused timing acceptance | `review-acceptance-failed` | The `step`, `stage` and `reason` |
| Malformed evidence JSON | `capture-json-invalid` | The `file`, `line` and `column` for syntax errors |

<a id="capture-json-diagnostics"></a>

## Read a capture error

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

This case exits with status 2 and writes a single JSON object to standard error. The fields identify the rejected Undo revision. Compare `expected` and `observed` before rerunning the adapter.

The capture verifier accepts mono 16-bit PCM in a standard WAV header or a WAVE_FORMAT_EXTENSIBLE header with the integer PCM subtype and 16 valid bits. It checks the WAV structure as well as the samples. An incorrect byte rate, a duplicate data chunk or bytes outside the RIFF container each produce the following diagnostic, even when the samples are identical.

```text
wav-invalid
```

For a different `stem-pcm-mismatch` error, `frame` gives the first frame outside tolerance. If the entire stem matches another reference output, `referenceMatches` names the matching outputs. Several names can appear when a peer save and Undo produce identical audio.

<a id="require-adapter-evidence"></a>

## Require evidence from a DAW adapter

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --require-evidence --diagnostics-json
```

Use this option when your test must verify the save conflict, Undo and the two timing approvals as well as the audio.

| Required file | Evidence it contains |
| --- | --- |
| `save-trace.json` | Save, conflict, Undo and Redo revisions |
| `review-proof.json` | Timing approval before and after the conflict |
| `tempo.musicxml` | Exact MusicXML input used in the approval |

Missing files are reported together. The output directory is retained for inspection. The default mode verifies the evidence files if supplied and also accepts a capture containing only the required OSTFP and WAV files and its capture metadata.

<a id="replay-capture-report"></a>

## Replay a retained capture report

Save the JSON output of verification or the adapter run with the captures. On replay, the checker repeats any JavaScript, Save trace and timing approval checks recorded in the report. A relocated Save trace or approval file can be supplied explicitly.

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --verify-evidence daw-report.json --diagnostics-json
```

The checker compares the archive and WAV identities in the report and checks the recorded hashes of the capture metadata, Save trace, approval file and MusicXML when available. A changed file produces `capture-report-mismatch` with its location, including the stage and channel for a stem. Earlier reports also replay using the identities and checks they recorded.

When checking the saved Manifest, Core and Production state, the checker compares exact numeric values and preserves JSON types. It accepts equivalent decimal spellings and reports a change from a Boolean to a number as an archive state mismatch.

Use `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` to record the SHA-256 of the supplied DAW executable and transaction log. Use `--source-commit COMMIT` with a full Git SHA to record the source revision and the checker identity. Both options work with `verify` and `run-adapter`. Repeat the options used to create the report when replaying it. The operator supplies the relationship between those files and the capture.
