# SPDX-License-Identifier: MIT
"""Compare scoped CLAP note delivery and rendered PCM on the same project clock."""

from importlib import import_module
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
import re
import struct
import sys


sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
clock = import_module("check_stacked_note_daw")
wav = import_module("check-retained-dawproject-capture")
SCOPE = "independent-offline-clap-overlap-delivery"
SPLIT_SCOPE = "independent-offline-clap-split-instances"
RATE = 48000
FRAMES = 24000


def read_notes(trace, velocities=(64, 96), *, project_start=0):
    if trace["sampleRate"] != RATE or trace["omitted"] != 0 or len(trace["events"]) != 2 * len(velocities):
        raise ValueError("Unexpected CLAP note count, sample rate or omission count.")
    events = []
    for event in trace["events"]:
        frame = clock.clap_timeline_frame(event, RATE) - project_start
        if (not 0 <= frame < FRAMES or event["type"] not in (0, 1) or event["port"] != 0
                or event["key"] != 69 or type(event["channel"]) is not int or not 0 <= event["channel"] < 16
                or type(event["noteId"]) is not int or event["noteId"] < -1
                or type(event["value"]) not in (int, float) or not isfinite(event["value"])
                or not 0 <= event["value"] <= 1
                or (events and frame < events[-1]["frame"])):
            raise ValueError("Unexpected CLAP note address, event type or order.")
        events.append({key: value for key, value in (
            ("frame", frame), ("type", "on" if event["type"] == 0 else "off"), ("noteId", event["noteId"]),
            ("channel", event["channel"]), ("velocity", event["value"]))})
    starts = [row["velocity"] for row in events if row["type"] == "on"]
    if len(starts) != len(velocities) or any(abs(actual - expected / 127) > 1e-7
                                             for actual, expected in zip(starts, velocities, strict=True)):
        raise ValueError("The trace does not carry the reviewed note starts and velocities.")
    return events


def verify(read, recalled_pcm):
    metadata = json.loads(read("delivery/capture.json", 65536))
    if not re.fullmatch(r"[0-9a-f]{64}", metadata["instrumentExecutableSha256"]):
        raise ValueError("Missing traced instrument identity.")
    cases = {}
    for case, second in (("same-channel", 0), ("separate-channels", 1)):
        expected = [(0, "on", 0), (2400, "on", second), (4800, "off", 0), (7200, "off", second)]
        observed = {}
        waveforms = []
        for index, role in enumerate(("primary", "peer")):
            events, waves = [], []
            for phase in ("saved", "reopened"):
                prefix = f"delivery/{case}-{role}-{phase}"
                events.append(read_notes(json.loads(read(f"{prefix}.json", 262144))))
                frames, pcm = wav.float32_wave(read(f"{prefix}.wav", 2_000_000), 2, RATE)
                if frames != FRAMES:
                    raise ValueError(f"{role}: expected the complete offline export.")
                waves.append(pcm)
            if events[0] != events[1] or waves[0] != waves[1]:
                raise ValueError(f"{case} {role}: events or PCM differ after reopen.")
            if case == "same-channel" and waves[0] != recalled_pcm[index]:
                raise ValueError(f"{role}: traced PCM differs from the saved-preset observation.")
            actual = [(row["frame"], row["type"], row["channel"]) for row in events[0]]
            ids = [row["noteId"] for row in events[0]]
            has_ids = min(ids) >= 0 and len(set(ids)) == 2
            if actual != expected:
                status = "delivery-differs"
            elif has_ids and ids[0:2] == ids[2:4]:
                status = "matched-by-note-id"
            elif all(value == -1 for value in ids):
                status = "matched-by-channel" if second else "timing-matches-without-note-ids"
            else:
                status = "note-ids-do-not-pair"
            observed[role] = {"status": status, "events": events[0]}
            if actual != expected:
                observed[role]["firstDifferentFrame"] = next(
                    min(received[0], authored[0]) for received, authored in zip(actual, expected, strict=True)
                    if received != authored)
            waveforms.append(waves[0])
        error = max(abs(left - right) for (left,), (right,) in zip(
            struct.iter_unpack("<f", waveforms[0]), struct.iter_unpack("<f", waveforms[1]), strict=True))
        cases[case] = {"expected": [{"frame": frame, "type": kind, "channel": channel}
                                   for frame, kind, channel in expected],
                       "hosts": observed, "betweenHostsPcmEqual": waveforms[0] == waveforms[1],
                       "betweenHostsMaxAbsoluteError": error}
    return {"scope": SCOPE, "instrumentExecutableSha256": metadata["instrumentExecutableSha256"], "cases": cases}


def verify_split_instances(read, preset):
    """Check isolated note gates and compare the mix against independently rendered solos."""
    metadata = json.loads(read("split-instances/capture.json", 65536))
    instrument = metadata["instrumentExecutableSha256"]
    if not re.fullmatch(r"[0-9a-f]{64}", instrument):
        raise ValueError("Missing instrument identity for the split-instance capture.")

    def pcm(prefix):
        frames, data = wav.float32_wave(read(f"{prefix}.wav", 2_000_000), 2, RATE)
        samples = [sample for (sample,) in struct.iter_unpack("<f", data)]
        if frames != FRAMES or not any(samples) or not all(map(isfinite, samples)):
            raise ValueError("Expected a finite, non-silent split-instance export of the reviewed extent.")
        return data

    roles, mixes = {}, []
    expected = ((0, 4800, 64), (2400, 7200, 96))
    for role in ("primary", "peer"):
        waveforms, timelines = [], []
        for phase in ("saved", "reopened"):
            prefix = f"split-instances/{role}-{phase}"
            snapshot = read(f"{prefix}-project", 8_000_000)
            if not snapshot or sha256(snapshot).hexdigest() != metadata[role][f"{phase}ProjectSha256"]:
                raise ValueError(f"{role} {phase}: the native project differs from its capture.")
            gates = []
            for instance, (start, end, velocity) in enumerate(expected, 1):
                if read(f"{prefix}-{instance}-state.bin", 4096) != preset:
                    raise ValueError(f"{role} {phase}: instance {instance} lacks the authorized state.")
                notes = read_notes(json.loads(read(f"{prefix}-{instance}.json", 262144)), (velocity,))
                on, off = notes
                if ([(row["frame"], row["type"], row["channel"]) for row in notes] !=
                        [(start, "on", 0), (end, "off", 0)] or on["noteId"] != off["noteId"]):
                    raise ValueError(f"{role} {phase}: instance {instance} changed the reviewed gate.")
                gates.append(notes)
            timelines.append(gates)
            waveforms.append(pcm(prefix))
        if timelines[0] != timelines[1] or waveforms[0] != waveforms[1]:
            raise ValueError(f"{role}: split-instance events or PCM differ after reopen.")
        solo_data = [pcm(f"split-instances/{role}-solo-{name}") for name in ("first", "second")]
        error = max(abs(mix - (first + second)) for (mix,), (first,), (second,) in zip(
            struct.iter_unpack("<f", waveforms[0]), *(struct.iter_unpack("<f", data) for data in solo_data), strict=True))
        if error > 1e-7:
            raise ValueError(f"{role}: split-instance mix differs from the sum of its solo controls.")
        roles[role] = {"instances": timelines[0], "maxSoloSumAbsoluteError": error,
                       "pcmSha256": sha256(waveforms[0]).hexdigest()}
        mixes.append(waveforms[0])
    cross_error = max(abs(left - right) for (left,), (right,) in zip(
        struct.iter_unpack("<f", mixes[0]), struct.iter_unpack("<f", mixes[1]), strict=True))
    return {"scope": SPLIT_SCOPE, "instrumentExecutableSha256": instrument, "sampleRateHz": RATE,
            "frameCount": FRAMES, "hosts": roles, "betweenHostsPcmEqual": mixes[0] == mixes[1],
            "betweenHostsMaxAbsoluteError": cross_error}
