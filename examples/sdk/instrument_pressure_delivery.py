# SPDX-License-Identifier: MIT
"""Verify a targeted pressure control against clean split-instance solos."""

from bisect import bisect_right
from hashlib import sha256
from importlib import import_module
from itertools import accumulate
import json
from math import isfinite
import struct

import instrument_overlap_delivery as overlap


capture = import_module("check-instrument-pressure-capture")
SCOPE = "independent-offline-clap-split-pressure"
GAIN_SCOPE = "independent-offline-clap-isolated-output-gain"
GAIN_STATE_HEADER = b"PDSP\x01\x00\x00\x00"
PLAYBACK_SCOPE = "native-clap-isolated-output-gain-playback"
PLAYBACK_FRAMES = 12000


def plan_isolated_gain(score, instrument_id, state, instance_by_note):
    """Translate the bounded reference audition's pressure to instance output gain."""
    _, pressure, frame = capture.audition_plan(score)
    notes, _ = capture.score_reader.stacked_note_inputs(score)
    if (not isinstance(instance_by_note, dict) or set(instance_by_note) != {note.id for note in notes}
            or any(not isinstance(value, str) or not value for value in instance_by_note.values())):
        raise ValueError("The isolated gain plan requires an instance assignment for every score note.")
    instance = instance_by_note[pressure.target_note_id]
    shared = [note.id for note in notes if note.id != pressure.target_note_id and instance_by_note[note.id] == instance]
    if shared:
        return {"status": "refused", "code": "REFERENCE.GAIN_TARGET_NOT_ISOLATED",
                "targetId": pressure.target_note_id, "projectFrame": frame, "instanceId": instance,
                "sharedNoteIds": shared, "cause": "Output gain would also affect another note on the same instance."}
    if (instrument_id != capture.transfer.NATIVE_NOTE_PLUGIN_ID or len(state) != 12
            or state[:8] != GAIN_STATE_HEADER):
        raise ValueError("The gain mapping requires the reference instrument and its exact state layout.")
    baseline, = struct.unpack_from("<f", state, 8)
    if not 0 < baseline <= 1:
        raise ValueError("The saved baseline gain must be finite and audible.")
    ratio = pressure.value / 127
    return {"status": "prepared", "route": "relative-pressure-to-isolated-output-gain",
            "targetNoteId": pressure.target_note_id, "instanceId": instance, "parameterId": 0,
            "midiValue": pressure.value, "linearRatio": ratio,
            "steps": [{"frame": 0, "value": baseline}, {"frame": frame, "value": baseline * ratio}]}


def packed_wave(read, path):
    raw = read(path, 2_000_000)
    frames, pcm = overlap.wav.float32_wave(raw, 2, overlap.RATE)
    if frames != overlap.FRAMES:
        raise ValueError("Pressure and clean controls must share the full export extent.")
    samples = tuple(sample for (sample,) in struct.iter_unpack("<f", pcm))
    if not all(map(isfinite, samples)):
        raise ValueError("Pressure and clean exports must contain finite samples.")
    return overlap.RATE, samples, {"sha256": sha256(raw).hexdigest(), "byteLength": len(raw)}, "float32"


def read_expression(trace, expected, expected_gate):
    events = trace["events"]
    expressions = [event for event in events if event["type"] == 4]
    notes = overlap.read_notes({**trace, "events": [event for event in events if event["type"] != 4]},
                               (expected["velocity"],))
    if notes != expected_gate:
        raise ValueError("Pressure capture differs from the clean note gates.")
    if not expressions:
        return None
    if len(expressions) != 1 or not expected["target"]:
        raise ValueError("Pressure was duplicated or reached the untargeted instance.")
    event, = expressions
    frame = overlap.clock.clap_timeline_frame(event, overlap.RATE)
    if (frame != expected["frame"] or event["expression"] != capture.CLAP_PRESSURE
            or event["port"] != 0 or event["channel"] != notes[0]["channel"] or event["key"] != 69
            or event["noteId"] not in (-1, notes[0]["noteId"])
            or type(event["value"]) not in (int, float) or not isfinite(event["value"])
            or abs(event["value"] - expected["ratio"]) > 1e-7):
        raise ValueError("The pressure value, position or address differs from the score.")
    return {"frame": frame, "noteId": event["noteId"], "ratio": event["value"]}


def verify(read, archive, preset, instrument_id, split):
    authorization, score, state = capture.transfer.authorize_required_preset(archive, preset, instrument_id)
    if state is None:
        raise ValueError(f"OSTFP pressure audition state is unavailable: {authorization['diagnostic']['code']}.")
    planned, pressure, frame = capture.audition_plan(score)
    ratio = pressure.value / 127
    metadata = json.loads(read("split-pressure/capture.json", 65536))
    if metadata["instrumentExecutableSha256"] != split["instrumentExecutableSha256"]:
        raise ValueError("Pressure and clean controls must use the same instrument binary.")

    hosts = {}
    for role in ("primary", "peer"):
        clean = split["hosts"][role]["instances"]
        if [(notes[0]["frame"], notes[1]["frame"]) for notes in clean] != [
                (note["startFrame"], note["endFrame"]) for note in planned]:
            raise ValueError(f"{role}: clean gates do not match the score's pressure audition.")
        expressions, exports = [], []
        for phase in ("saved", "reopened"):
            prefix = f"split-pressure/{role}-{phase}"
            project = read(f"{prefix}-project", 8_000_000)
            if not project or sha256(project).hexdigest() != metadata[role][f"{phase}ProjectSha256"]:
                raise ValueError(f"{role} {phase}: native pressure project differs from the capture.")
            for i, velocity in enumerate((64, 96), 1):
                if read(f"{prefix}-{i}-state.bin", 4096) != state:
                    raise ValueError(f"{role} {phase}: instance {i} differs from the authorized preset.")
                observation = read_expression(json.loads(read(f"{prefix}-{i}.json", 262144)),
                                              {"target": i == 1, "frame": frame, "ratio": ratio, "velocity": velocity},
                                              clean[i - 1])
                if i == 1:
                    expressions.append(observation)
            exports.append(packed_wave(read, f"{prefix}.wav"))
        if expressions[0] != expressions[1] or exports[0][1] != exports[1][1]:
            raise ValueError(f"{role}: pressure delivery or PCM changed after reopen.")
        prefix = f"split-instances/{role}"
        first = packed_wave(read, f"{prefix}-solo-first.wav")
        second = packed_wave(read, f"{prefix}-solo-second.wav")
        if second[1] != packed_wave(read, f"split-pressure/{role}-solo-second.wav")[1]:
            raise ValueError(f"{role}: the untargeted solo differs from its clean reference.")
        expression = overlap.clock.assess_expression(first, second, *exports, frame, ratio, planned[0]["endFrame"])
        if expressions[0] is None:
            if not expression["diagnostics"] or exports[0][1] != packed_wave(read, f"{prefix}-saved.wav")[1]:
                raise ValueError(f"{role}: a missing pressure event did not reproduce the unexpressed mix.")
            status = "observed-unavailable"
        else:
            if expression["diagnostics"]:
                raise ValueError(f"{role}: PCM differs from the addressed expression: {expression['diagnostics']}.")
            status = "verified"
        hosts[role] = {"status": status, "deliveredPressure": expressions[0], "untargetedSoloEqual": True,
                       "matchedAfterReopen": True, "expression": expression}
    return {"scope": SCOPE, "targetNoteId": pressure.target_note_id, "projectFrame": frame,
            "midiValue": pressure.value, "linearRatio": ratio, "hosts": hosts}


def read_gain(trace, expected_gate, plan, *, project_start=0):
    parameters = [event for event in trace["events"] if event["type"] == 5]
    notes = overlap.read_notes({**trace, "events": [event for event in trace["events"] if event["type"] != 5]},
                               (64 if plan else 96,), project_start=project_start)
    if notes != expected_gate or (plan is None and parameters):
        raise ValueError("The gain route changed the clean note gates or addressed the second instance.")
    if plan is None:
        return None
    baseline, step = plan["steps"]
    delivered = None
    for event in parameters:
        if (event["paramId"] != plan["parameterId"]
                or any(event[key] != -1 for key in ("port", "channel", "key", "noteId"))
                or type(event["value"]) not in (int, float) or not isfinite(event["value"])):
            raise ValueError("Expected the finite, instance-wide output gain parameter.")
        playing = event["transportFlags"] & 16
        frame = overlap.clock.clap_timeline_frame(event, overlap.RATE) - project_start if playing else None
        reduced = frame is not None and frame >= step["frame"]
        if abs(event["value"] - (step if reduced else baseline)["value"]) > 1e-7:
            raise ValueError("The delivered gain differs from the planned automation.")
        if reduced and delivered is None:
            delivered = {"frame": frame, "value": event["value"], "parameterId": event["paramId"]}
    if delivered is None or delivered["frame"] != step["frame"]:
        raise ValueError("The reduced gain was not delivered at the planned frame.")
    return delivered


def verify_gain(read, archive, preset, instrument_id, split, pressure):
    authorization, score, state = capture.transfer.authorize_required_preset(archive, preset, instrument_id)
    if state is None:
        raise ValueError(f"OSTFP gain audition state is unavailable: {authorization['diagnostic']['code']}.")
    meta = json.loads(read("split-gain/capture.json", 65536))
    role = meta["hostRole"]
    if role != "peer" or pressure["hosts"][role]["status"] != "observed-unavailable":
        raise ValueError("The gain trial requires the peer's native delivery loss control.")
    instrument_hash = meta["instrumentExecutableSha256"]
    if len(instrument_hash) != 64 or any(char not in "0123456789abcdef" for char in instrument_hash):
        raise ValueError("The gain trial needs the traced instrument binary identity.")
    planned, pressure_event, frame = capture.audition_plan(score)
    notes, _ = capture.score_reader.stacked_note_inputs(score)
    if meta["instanceByNote"] != {notes[0].id: "first", notes[1].id: "second"}:
        raise ValueError("The observed gain trial requires separate target and untouched instances.")
    plan = plan_isolated_gain(score, instrument_id, state, meta["instanceByNote"])
    if plan["instanceId"] != "first":
        raise ValueError("The first instance must carry the pressure target.")
    refused = plan_isolated_gain(score, instrument_id, state, meta["sharedInstanceByNote"])
    if refused["status"] != "refused":
        raise ValueError("The shared-instance control must be refused.")
    exports, steps = [], []
    clean = split["hosts"][role]["instances"]
    for phase in ("saved", "reopened"):
        prefix = f"split-gain/{phase}"
        project = read(f"{prefix}-project", 8_000_000)
        if not project or sha256(project).hexdigest() != meta[f"{phase}ProjectSha256"]:
            raise ValueError("The gain trial project differs from its capture record.")
        for i in (1, 2):
            if read(f"{prefix}-{i}-state.bin", 4096) != state:
                raise ValueError("A gain trial instance differs from the authorized preset.")
            observed = read_gain(json.loads(read(f"{prefix}-{i}.json", 262144)), clean[i - 1],
                                 plan if i == 1 else None)
            if i == 1:
                steps.append(observed)
        exports.append(packed_wave(read, f"{prefix}.wav"))
    first = packed_wave(read, f"split-instances/{role}-solo-first.wav")
    second = packed_wave(read, f"split-instances/{role}-solo-second.wav")
    if (second[1] != packed_wave(read, "split-gain/solo-second.wav")[1]
            or exports[0][1] != exports[1][1] or steps[0] != steps[1]):
        raise ValueError("The untouched solo, gain step or PCM changed after reopen.")
    expression = overlap.clock.assess_expression(first, second, *exports, frame, pressure_event.value / 127,
                                                 planned[0]["endFrame"])
    native = packed_wave(read, "split-pressure/primary-saved.wav")
    if pressure["hosts"]["primary"]["status"] != "verified":
        raise ValueError("The gain trial requires a verified native pressure comparison.")
    max_error = max(abs(left - right) for left, right in zip(exports[0][1], native[1], strict=True))
    if expression["diagnostics"] or max_error > 2**-22:
        raise ValueError("The gain trial differs from its expected or native-pressure PCM.")
    return {"scope": GAIN_SCOPE, "hostRole": role, "instrumentExecutableSha256": instrument_hash,
            "route": plan, "deliveredGainStep": steps[0], "sharedInstanceControl": refused,
            "untargetedSoloEqual": True, "matchedAfterReopen": True, "nativePressureMaxAbsoluteError": max_error}


def playback_slice(trace, pcm, *, project_start=0, playback_frames=PLAYBACK_FRAMES):
    if type(playback_frames) is not int or playback_frames <= 0:
        raise ValueError("Expected a positive callback comparison frame count.")
    timing, layout = trace["callbackTiming"], trace["callbackPcm"]
    blocks = timing["blocks"]
    if (timing["omitted"] != 0 or not blocks
            or any(len(row) != 3 or any(type(v) is not int for v in row)
                   or not 0 < row[0] <= 8192 or row[1] < 0 or row[2] != 1 for row in blocks)):
        raise ValueError("Expected a complete sequence of successful callback observations.")
    boundaries = list(accumulate(row[0] for row in blocks))
    if (layout["encoding"] != "float32-interleaved" or layout["byteOrder"] != "little"
            or layout["channels"] != 2 or layout["written"] is not True
            or layout["frames"] != layout["activationFrames"] or boundaries[-1] != layout["frames"]
            or len(pcm) != boundaries[-1] * 8):
        raise ValueError("Callback PCM extent does not match the observed callback sequence.")
    origins = set()
    for event in trace["events"]:
        frame = event["frame"]
        if type(frame) is not int or not 0 <= frame < boundaries[-1]:
            raise ValueError("A recorded event lies outside callback PCM.")
        index = bisect_right(boundaries, frame)
        start = boundaries[index - 1] if index else 0
        if frame - start != event["offset"]:
            raise ValueError("A recorded event offset differs from the callback partition.")
        if event["transportFlags"] & 16:
            origins.add(frame - overlap.clock.clap_timeline_frame(event, overlap.RATE))
    if len(origins) != 1:
        raise ValueError("Expected a single project origin across playing events.")
    origin, = origins
    start = origin + project_start
    if origin < 0 or start + playback_frames > boundaries[-1]:
        raise ValueError("Callback PCM does not span the complete audition.")
    segment = pcm[start * 8:(start + playback_frames) * 8]
    samples = tuple(value for value, in struct.iter_unpack("<f", segment))
    if not all(map(isfinite, samples)):
        raise ValueError("The callback audition contains non-finite samples.")
    return segment, samples, {"blocks": len(blocks), "sizes": sorted({row[0] for row in blocks}),
                              "maxNanoseconds": max(row[1] for row in blocks),
                              "blocksOverAudioDuration": sum(row[1] * overlap.RATE > row[0] * 10**9 for row in blocks)}


def verify_gain_playback(read, state, split, gain):
    meta = json.loads(read("gain-playback/capture.json", 65536))
    if meta["instrumentExecutableSha256"] != gain["instrumentExecutableSha256"]:
        raise ValueError("Offline and playback captures must use the same instrument executable.")
    plan = gain["route"]
    role = gain["hostRole"]
    offline = packed_wave(read, "split-gain/saved.wav")[1][:PLAYBACK_FRAMES * 2]
    second = packed_wave(read, "split-gain/solo-second.wav")[1][:PLAYBACK_FRAMES * 2]
    rendered, runs = None, {}
    for configuration in ("short", "long"):
        sizes = set()
        for phase in ("saved", "reopened"):
            prefix = f"gain-playback/{configuration}-{phase}"
            if read(f"{prefix}-project", 8_000_000) != read(f"split-gain/{phase}-project", 8_000_000):
                raise ValueError("Playback must open the same project snapshots as the offline check.")
            device = meta[configuration][phase]
            position = device["playPositionSeconds"]
            if (device["sampleRateHz"] != overlap.RATE or type(position) not in (float, int)
                    or not isfinite(position) or position < PLAYBACK_FRAMES / overlap.RATE):
                raise ValueError("Expected a full playback audition at the fixture sample rate.")
            instances, waveforms, step = [], [], None
            for i in (1, 2):
                if read(f"{prefix}-{i}-state.bin", 4096) != state:
                    raise ValueError("Playback instrument state differs from the authorized preset.")
                trace = json.loads(read(f"{prefix}-{i}.json", 1_000_000))
                observed = read_gain(trace, split["hosts"][role]["instances"][i - 1], plan if i == 1 else None)
                if i == 1:
                    step = observed
                pcm = read(f"{prefix}-{i}.f32", 2_000_000)
                raw, samples, timing = playback_slice(trace, pcm)
                sizes.update(timing["sizes"])
                instances.append({**timing, "auditionPcmSha256": sha256(raw).hexdigest()})
                waveforms.append((raw, samples))
            raw_pair = [raw for raw, _ in waveforms]
            if rendered is None:
                rendered = raw_pair
            first_pcm, second_pcm = (samples for _, samples in waveforms)
            error = max(abs(a + b - expected) for a, b, expected in zip(first_pcm, second_pcm, offline, strict=True))
            if (step != gain["deliveredGainStep"] or raw_pair != rendered or second_pcm != second or error > 2**-22):
                raise ValueError("The gain step, untouched voice or playback PCM differs from its reference.")
            runs[f"{configuration}-{phase}"] = {"device": device, "instances": instances,
                                                "mixMaxAbsoluteError": error, "deliveredGainStep": step}
        if len(sizes) != 1 or sizes != {meta[configuration][phase]["reportedBlockFrames"] for phase in ("saved", "reopened")}:
            raise ValueError("Each playback configuration must reproduce its reported callback size.")
    if runs["short-saved"]["device"]["reportedBlockFrames"] >= runs["long-saved"]["device"]["reportedBlockFrames"]:
        raise ValueError("The two playback configurations must use distinct ordered callback sizes.")
    return {"scope": PLAYBACK_SCOPE, "hostRole": role, "sampleRateHz": overlap.RATE,
            "frameCount": PLAYBACK_FRAMES, "identicalPcmAcrossPlaybackRuns": True, "runs": runs}
