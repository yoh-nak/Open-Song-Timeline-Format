# SPDX-License-Identifier: MIT
"""Stage and replay sampled Windows C ABI wait-chain evidence."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import re


FORMAT = "OSTF-PortableDSP-WaitChain-Evidence-1"
SCOPE = "windows-sampled-synchronous-wait-chains"
FILES = ("runs.log", "injected-wait.log")
RUN = re.compile(
    r"Wait-chain mutex control observed\. Serial C ABI (\d+) Hz partition (\d+): (\d+) callbacks, "
    r"(\d+) active wait-chain snapshots, (\d+) waiting or unknown, exact final PCM"
)
CONTROL = re.compile(r"Wait-chain probe did not pass: mutex control=1, active samples=(\d+), waiting or unknown=(\d+)")
PASSED = re.compile(r"(?:\d+/\d+\s+)?Test #\d+: portable_dsp_c_wait_chain\s+\.+\s+Passed\s+[\d.]+ sec")


def digest(data):
    return sha256(data).hexdigest()


def read(path, limit=65536):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path.name}: evidence exceeds its size limit")
    return data


def log_text(data):
    encoding = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
    return data.decode(encoding)


def observation(runs, control):
    parsed = [RUN.fullmatch(line) for line in runs]
    if len(parsed) != 5 or not all(parsed):
        raise ValueError("Expected five calibrated wait-chain runs")
    rows = [tuple(map(int, match.groups())) for match in parsed]
    if any((rate, partition, callbacks) != (48000, 128, 32768) or active < 1 or waiting != 0
           for rate, partition, callbacks, active, waiting in rows):
        raise ValueError("The callback shape or sampled wait results changed")
    injected = CONTROL.fullmatch(control)
    if injected is None:
        raise ValueError("Expected calibrated rejection of the injected wait")
    active, waiting = map(int, injected.groups())
    if not 0 < waiting <= active:
        raise ValueError("The injected wait was not detected in the active window")
    return {
        "scope": SCOPE, "platform": "Windows-x64", "sampleRateHz": 48000,
        "framesPerCallback": 128, "callbacksPerRun": 32768,
        "runs": [{"activeSnapshots": row[3], "waitingOrUnknown": row[4], "finalPcm": "matched"} for row in rows],
        "injectedWait": {"activeSnapshots": active, "waitingOrUnknown": waiting, "outcome": "failed-as-expected"},
    }


def stage(directory, measurement, repeat_log, control_log, library):
    if library.name != "portable_dsp_c.dll" or len({repeat_log.name, control_log.name, library.name}) != 3:
        raise ValueError("Expected distinct logs and the recorded Portable DSP C ABI DLL")
    report = json.loads(read(measurement))
    repeat, control = read(repeat_log), read(control_log)
    sources = {repeat_log.name: digest(repeat), control_log.name: digest(control),
               library.name: digest(read(library, 16_000_000))}
    if report.pop("fileSha256") != sources:
        raise ValueError("Captured logs or DLL differ from the measurement identities")
    lines = log_text(repeat).splitlines()
    runs = [re.sub(r"^\d+: ", "", line) for line in lines if "Wait-chain mutex control observed." in line]
    passed = sum(PASSED.fullmatch(line.strip()) is not None for line in lines)
    summaries = ("100% tests passed, 0 tests failed out of 1", "100% tests passed out of 1")
    if passed != len(runs) or not any(summary in lines for summary in summaries):
        raise ValueError("The CTest repeat transcript does not record five passing runs")
    control_line = log_text(control).strip()
    expected = observation(runs, control_line)
    if json.dumps(expected, sort_keys=True) != json.dumps(report, sort_keys=True):
        raise ValueError("The measurement does not match the observed output lines")
    payload = {FILES[0]: ("\n".join(runs) + "\n").encode(), FILES[1]: (control_line + "\n").encode()}
    manifest = {"format": FORMAT, "observation": expected, "sourceSha256": sources,
                "files": {name: digest(data) for name, data in payload.items()}}
    directory.mkdir()
    for name, data in payload.items():
        (directory / name).write_bytes(data)
    (directory / "capture.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return verify(directory)


def verify(directory):
    manifest = json.loads(read(directory / "capture.json"))
    if manifest["format"] != FORMAT:
        raise ValueError("Unsupported wait-chain evidence format")
    payload = {name: read(directory / name) for name in FILES}
    if manifest["files"] != {name: digest(data) for name, data in payload.items()}:
        raise ValueError("Retained wait-chain logs differ from the manifest")
    expected = observation(payload[FILES[0]].decode().splitlines(), payload[FILES[1]].decode().strip())
    if json.dumps(expected, sort_keys=True) != json.dumps(manifest["observation"], sort_keys=True):
        raise ValueError("Retained wait-chain logs do not support the recorded observation")
    sources = manifest["sourceSha256"]
    if "portable_dsp_c.dll" not in sources or len(sources) != 3 or any(
        not isinstance(value, str) or re.fullmatch(r"[a-f0-9]{64}", value) is None for value in sources.values()
    ):
        raise ValueError("Expected the original logs and native DLL identities")
    return {"status": "matched", **expected, "recordedLibrarySha256": sources["portable_dsp_c.dll"]}


def main():
    parser = ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    prepare = sub.add_parser("stage")
    for name in ("directory", "measurement", "repeat_log", "control_log", "library"):
        prepare.add_argument(name, type=Path)
    sub.add_parser("verify").add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "stage":
            result = stage(args.directory, args.measurement, args.repeat_log, args.control_log, args.library)
        else:
            result = verify(args.directory)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay wait-chain evidence: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
