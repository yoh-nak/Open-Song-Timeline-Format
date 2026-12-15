# SPDX-License-Identifier: MIT
"""Verify the rehearsal-qualified source gate against a real REAPER capture."""

from argparse import ArgumentParser
from base64 import b64decode
from fractions import Fraction
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import re
from struct import iter_unpack

from ostf_sdk import SDK_VERSION, SdkError

from frozen_restore_boundary import READY_FORMAT, RETAINED_FORMAT, TIMING_FORMAT, select_frozen_source

mixed = import_module("check-frozen-mixed-live")
gate, audio, digest = mixed.gate, mixed.audio, mixed.digest
PHASES = {"first": None, "reopen": None, "timing-mismatch": "source-timing-mismatch",
          "timing-unavailable": "source-timing-unavailable"}
CLAP_SECTIME_FACTOR = 1 << 31


def read(directory, name, limit=131_072):
    return gate.routes.read(directory / name, limit)


def project_clock(project):
    text = project.decode("utf-8").replace("\r\n", "\n")
    text = re.sub(r'^(<REAPER_PROJECT 0\.1 "[^"]+") \d+ 0$', r'\1 0 0', text, flags=re.M | re.ASCII)
    return tuple(line for line in text.splitlines() if line != "    LANEREC -1 -1 -1 0")


def note_frames(capture, phase, midi, boundary, lead):
    root = capture / phase
    trace = json.loads(read(root, "notes-0.json", 1_048_576))
    if trace["sampleRate"] != audio.RATE or trace["omitted"] or trace["callbackTiming"]["omitted"]:
        raise ValueError(f"{phase}: incomplete note trace.")
    blocks = {}
    cursor = 0
    for count, _, status in trace["callbackTiming"]["blocks"]:
        if count <= 0 or status != 1:
            raise ValueError(f"{phase}: incomplete instrument callback.")
        blocks[cursor] = count
        cursor += count
    events = trace["events"]
    if [row["midi"] for row in events] != midi:
        raise ValueError(f"{phase}: instrument MIDI differs from the reviewed note.")
    observed = []
    origin = None
    for row in events:
        callback = row["frame"] - row["offset"]
        if (row["type"] != 10 or (row["transportFlags"] & 0x12) != 0x12
                or not 0 <= row["offset"] < blocks.get(callback, 0)):
            raise ValueError(f"{phase}: the event lacks a valid callback timestamp.")
        position = round(Fraction(row["transportSecondsQ31"] * audio.RATE, CLAP_SECTIME_FACTOR))
        frame = position + row["offset"] - row["transportOffset"]
        current_origin = row["frame"] - frame
        if origin is not None and origin != current_origin:
            raise ValueError(f"{phase}: the two events disagree on the project time origin.")
        origin = current_origin
        observed.append(frame)
    pcm = trace["callbackPcm"]
    start = origin + boundary
    if (pcm["file"] != "notes-0.f32" or not pcm["written"] or pcm["channels"] != 2
            or pcm["encoding"] != "float32-interleaved" or pcm["byteOrder"] != "little"
            or cursor != pcm["frames"] or cursor != pcm["activationFrames"]
            or not 0 <= start < start + audio.FRAMES <= cursor):
        raise ValueError(f"{phase}: incomplete direct instrument PCM.")
    data = read(root, pcm["file"], 8 * cursor)
    if len(data) != 8 * cursor:
        raise ValueError(f"{phase}: truncated direct instrument PCM.")
    values = iter_unpack("<f", data[8 * start:8 * (start + audio.FRAMES)])
    if any(not isfinite(value) or abs(round(value * audio.SCALE) - expected) > 1
           for (value,), expected in zip(values, lead, strict=True)):
        raise ValueError(f"{phase}: the instrument waveform differs from the reviewed lead.")
    return observed


def verify(evidence, pin, rehearsal, capture, *, positive_only=False):
    payloads, approved, basis, reasons = mixed.inputs(evidence, pin)
    boundary = basis["boundaryFrame"]
    _, _, _, _, _, pitch, velocity, first, last = map(int, payloads["recipe.txt"].split())
    expected = [boundary + first, boundary + last]
    midi = [[144, pitch, velocity], [128, pitch, 0]]
    waves = []
    for name in ("lead.wav", "peer.wav"):
        wanted = payloads[name]
        if any(read(directory, name, len(wanted)) != wanted for directory in (rehearsal, capture)):
            raise ValueError(f"The capture does not use the reviewed {name}.")
        waves.append(audio.samples(audio.read_capture(wanted)))
    lead, peer = waves
    cycle = [a + b for a, b in zip(lead, peer, strict=True)]
    reports = {}
    phases = ("first", "reopen") if positive_only else PHASES
    for phase in phases:
        issue = PHASES[phase]
        seed = "reopen" if phase == "reopen" else "first"
        original = read(rehearsal, f"{seed}.rpp")
        current = read(capture, f"{phase}.rpp")
        before = b64decode(read(capture, f"{phase}-before.b64", 256), validate=True)
        after = b64decode(read(capture, f"{phase}-after.b64", 256), validate=True)
        completed = read(capture, f"{phase}-completed.rpp")
        gate.verify_project(current, before, phase, None, dynamic=True)
        gate.verify_project(completed, approved, phase, None, dynamic=True)
        if project_clock(original) != project_clock(current) or before == approved or after != approved:
            raise ValueError(f"{phase}: save state or route differs from the rehearsal.")
        observed = note_frames(rehearsal, seed, midi, boundary, lead)
        if observed != expected or note_frames(capture, phase, midi, boundary, lead) != expected:
            raise ValueError(f"{phase}: a host event differs from the reviewed score clock.")
        attempted, ready, admitted, armed_at, selected, count, armed, published = gate.integer_fields(
            capture / f"{phase}-switch.tsv")
        active = issue is None
        if ((attempted, admitted, armed_at, selected, count, armed, published) !=
                (1, 1, boundary, int(active), 1, 2, 2 if active else 0)
                or not 0 < ready < boundary - gate.PREFIX
                or read(capture, f"{phase}-timing-gate.tsv", 8) != (b"1" if active else b"0")):
            raise ValueError(f"{phase}: the host did not observe the expected timing gate.")
        binding = {**basis, "routeId": f"reaper/{phase}/{digest(current)}"}
        make_ready = {"format": READY_FORMAT, "binding": binding, "readbackSha256": digest(after),
                      "readyFrame": gate.PREFIX + ready}
        retained = {"format": RETAINED_FORMAT, "binding": binding, "verifiedWaveSha256": digest(payloads["lead.wav"])}
        timing = None
        if phase != "timing-unavailable":
            frames = list(map(int, read(capture, f"{phase}-timing-frames.txt", 128).split()))
            offered = [observed[0] - 1, observed[1]] if phase == "timing-mismatch" else observed
            if frames != offered:
                raise ValueError(f"{phase}: the recording does not use the expected rehearsal observation.")
            timing = {"format": TIMING_FORMAT, "binding": binding, "observedFrames": offered, "readyFrame": gate.PREFIX + ready}
        elif (capture / f"{phase}-timing-frames.txt").exists():
            raise ValueError("The unavailable control contains a timing receipt.")
        decision = select_frozen_source(binding, retained, make_ready, expected_frames=expected, timing=timing)
        if ([row["code"] for row in decision["diagnostics"]] != ([] if active else [issue])
                or decision["selectedSource"] != ("native" if active else "retained")):
            raise ValueError(f"{phase}: host selection disagrees with timing-qualified source policy.")
        version, driver, rate, block, length, gaps = read(capture, f"{phase}-capture.tsv", 1024).decode("ascii").split("\t")
        count_frames = 3 * audio.FRAMES
        if driver != "WASAPI" or int(rate) != audio.RATE or int(float(length)) != count_frames or float(gaps) != 0:
            raise ValueError(f"{phase}: incomplete host callback capture.")
        data = read(capture, f"{phase}.f32le", count_frames * 8)
        measured = list(iter_unpack("<f", data))
        if not all(isfinite(value) for value, in measured):
            raise ValueError(f"{phase}: nonfinite host audio.")
        size = 2 * audio.FRAMES
        errors = [
            max(abs(round(value * audio.SCALE) - sample)
                for (value,), sample in zip(measured[index * size:(index + 1) * size], cycle, strict=True))
            for index in range(3)
        ]
        if max(errors) > int(active) or any(errors[:2]):
            raise ValueError(f"{phase}: the host mix differs from its reviewed sources.")
        reports[phase] = {"host": version, "reportedBlockFrames": int(block), "frames": count_frames,
                          "transportEventFrames": observed, "decision": decision, "switchProjectFrame": boundary,
                          "maxPcm24DifferenceByCycle": errors, "masterPcmSha256": digest(data)}
    if (reports["first"]["masterPcmSha256"] != reports["reopen"]["masterPcmSha256"]
            or (not positive_only and reports["timing-mismatch"]["masterPcmSha256"]
                != reports["timing-unavailable"]["masterPcmSha256"])):
        raise ValueError("The aligned or fallback playback did not reproduce.")
    return {"scope": "reaper-rehearsal-qualified-native-callbacks", "sdkVersion": SDK_VERSION,
            "suiteSha256": pin, "sourceReasons": reasons, "sampleRateHz": audio.RATE, "runs": reports}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("rehearsal", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.rehearsal, args.capture), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Qualified REAPER switch replay failed: {error}\n")


if __name__ == "__main__":
    main()
