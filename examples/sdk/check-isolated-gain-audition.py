# SPDX-License-Identifier: MIT
"""Generate a host-neutral isolated gain fixture or verify a receiving host's capture."""

import argparse
from importlib import import_module
import json
from math import isfinite, sin, tau
from pathlib import Path
import struct

from ostf_sdk import SDK_VERSION

import instrument_pressure_delivery as gain


SOURCE = gain.capture.score_reader.SOURCE
TRANSFER = gain.capture.transfer
WAVE = gain.overlap.wav
RATE = gain.overlap.RATE
FRAMES = gain.overlap.FRAMES
TOLERANCE = 2**-22
STATE = gain.GAIN_STATE_HEADER + struct.pack("<f", 0.5)
PLUGIN_ID = TRANSFER.NATIVE_NOTE_PLUGIN_ID
ATTACK_FRAMES = 48
RELEASE_FRAMES = 480


def stereo_wave(samples):
    pcm = b"".join(struct.pack("<ff", sample, sample) for sample in samples)
    fmt = struct.pack("<HHIIHH", 3, 2, RATE, RATE * 8, 8, 32)
    chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(pcm)) + pcm
    return b"RIFF" + struct.pack("<I", len(chunks) + 4) + b"WAVE" + chunks


def expected_voice(note, output_gain):
    """Independent sine formula for this example's attack, release and linear gain."""
    result = [0.0] * FRAMES
    start, stop = note["startFrame"], note["endFrame"]
    angular_rate = tau * 440 * 2 ** ((note["pitch"] - 69) / 12) / RATE
    level = note["velocity"] / (8 * 127)
    for frame in range(start, stop + RELEASE_FRAMES):
        envelope = (min(1, (frame - start + 1) / ATTACK_FRAMES) if frame < stop
                    else (stop + RELEASE_FRAMES - frame - 1) / RELEASE_FRAMES)
        result[frame] = sin((frame - start) * angular_rate) * level * envelope * output_gain
    return result


def fixture():
    score = SOURCE.read_bytes()
    archive = TRANSFER.package(score, STATE, PLUGIN_ID, required_preset=STATE)
    authorization, restored_score, state = TRANSFER.authorize_required_preset(archive, STATE, PLUGIN_ID)
    if restored_score != score or state != STATE:
        raise ValueError("The reference OSTFP did not authorize its exact Score and preset.")
    gates, _, _ = gain.capture.audition_plan(score)
    notes, _ = gain.capture.score_reader.stacked_note_inputs(score)
    for gate, note in zip(gates, notes, strict=True):
        gate.update(noteId=note.id, velocity=note.velocity)
    routing = {gate["noteId"]: gate["instanceId"] for gate in gates}
    route = gain.plan_isolated_gain(score, PLUGIN_ID, state, routing)
    shared = gain.plan_isolated_gain(score, PLUGIN_ID, state, dict.fromkeys(routing, route["instanceId"]))
    baseline, step = route["steps"]
    first, second = (expected_voice(gate, baseline["value"]) for gate in gates)
    expressed = [sample * (route["linearRatio"] if frame >= step["frame"] else 1)
                 for frame, sample in enumerate(first)]
    files = {"source.ostfp": archive, "preset.bin": state, "first-clean.wav": stereo_wave(first),
             "second.wav": stereo_wave(second),
             "mix-clean.wav": stereo_wave(a + b for a, b in zip(first, second, strict=True)),
             "mix-gain.wav": stereo_wave(a + b for a, b in zip(expressed, second, strict=True))}
    plan = {"format": "OSTF-IsolatedGainAudition-1", "sdkVersion": SDK_VERSION,
            "sampleRateHz": RATE, "frameCount": FRAMES, "channels": 2, "sourceTickStretch": gain.capture.AUDITION_STRETCH,
            "instrumentId": PLUGIN_ID, "archiveIdentity": authorization["archiveIdentity"],
            "presetIdentity": authorization["suppliedPreset"], "notes": gates, "route": route,
            "sharedInstanceControl": shared, "absoluteTolerance": TOLERANCE,
            "files": {name: {"sha256": TRANSFER.digest(data), "byteLength": len(data)} for name, data in files.items()}}
    return plan, files


def compare_wave(actual, expected, name):
    count, pcm = WAVE.float32_wave(actual, 2, RATE)
    expected_count, reference = WAVE.float32_wave(expected, 2, RATE)
    if count != expected_count:
        raise ValueError(f"{name}: unexpected export frame count.")
    findings = []
    maximum = 0.0
    for index, ((left,), (right,)) in enumerate(zip(struct.iter_unpack("<f", pcm),
                                                    struct.iter_unpack("<f", reference), strict=True)):
        error = abs(left - right)
        if not isfinite(error) or error > TOLERANCE:
            if not findings:
                frame, channel = divmod(index, 2)
                findings.append({"code": "REFERENCE.AUDITION_PCM_DIFFERS", "targetId": name,
                                 "frame": frame, "channel": channel,
                                 "cause": "The sample is non-finite or outside the authored PCM tolerance."})
        if isfinite(error):
            maximum = max(maximum, error)
    return pcm, {"pcmSha256": TRANSFER.digest(pcm), "maxAbsoluteError": maximum, "diagnostics": findings}


def verify_trace(trace, note, route):
    events = {**trace, "events": [event for event in trace["events"] if event["type"] != 5]}
    gate = gain.overlap.read_notes(events, (note["velocity"],))
    start, stop = gate
    if ((start["frame"], stop["frame"]) != (note["startFrame"], note["endFrame"])
            or (start["type"], stop["type"]) != ("on", "off")
            or start["channel"] != note["channel"] or stop["channel"] != note["channel"]
            or start["noteId"] != stop["noteId"]):
        raise ValueError(f"{note['noteId']}: the saved route changed a note gate or address.")
    return gain.read_gain(trace, gate, route)


def verify(directory, plan, files):
    read = lambda name, limit: WAVE.read_bounded(directory / name, limit)
    meta = json.loads(read("capture.json", 65536))
    identity_keys = ("host", "hostVersion", "os", "architecture")
    if any(not isinstance(meta[key], str) or not meta[key].strip() for key in identity_keys):
        raise ValueError("Record the receiving host, version, operating system and architecture.")
    hash_keys = ("hostExecutableSha256", "instrumentExecutableSha256")
    if any(len(meta[key]) != 64 or any(char not in "0123456789abcdef" for char in meta[key]) for key in hash_keys):
        raise ValueError("Record SHA-256 identities for both receiving binaries.")
    encoded = json.loads(read("audition.json", 65536))
    if any(encoded[key] != plan[key] for key in ("format", "sdkVersion", "notes", "route", "sharedInstanceControl",
                                                "archiveIdentity", "presetIdentity", "absoluteTolerance")):
        raise ValueError("The supplied audition plan differs from the authored fixture.")
    if read("source.ostfp", TRANSFER.LIMITS.max_archive_bytes) != files["source.ostfp"]:
        raise ValueError("The originating OSTFP bytes changed.")
    if read("preset.bin", 4096) != files["preset.bin"]:
        raise ValueError("The authorized preset bytes changed.")
    reports, diagnostics, exports = {}, [], []
    for phase in ("saved", "reopened"):
        project = read(f"{phase}-project", 8_000_000)
        digest = TRANSFER.digest(project)
        if digest != meta[f"{phase}ProjectSha256"]:
            raise ValueError(f"{phase}: the project bytes differ from the recorded identity.")
        steps = []
        for note in plan["notes"]:
            prefix = f"{phase}-{note['instanceId']}"
            if read(f"{prefix}-state.bin", 4096) != STATE:
                raise ValueError(f"{prefix}: the instrument state differs from the authorized preset.")
            target = note["noteId"] == plan["route"]["targetNoteId"]
            step = verify_trace(json.loads(read(f"{prefix}.json", 262144)), note, plan["route"] if target else None)
            if step is not None:
                steps.append(step)
        pcm, comparison = compare_wave(read(f"{phase}.wav", 2_000_000), files["mix-gain.wav"], phase)
        exports.append(pcm)
        diagnostics.extend(comparison.pop("diagnostics"))
        reports[phase] = {**comparison, "projectSha256": digest, "deliveredGain": steps}
    exact = exports[0] == exports[1]
    if not exact:
        diagnostics.append({"code": "REFERENCE.AUDITION_REOPEN_PCM_DIFFERS", "targetId": "reopened",
                            "cause": "The reopened export PCM does not match the saved export PCM."})
    _, solo = compare_wave(read("solo-second.wav", 2_000_000), files["second.wav"], "solo-second")
    diagnostics.extend(solo.pop("diagnostics"))
    return {"format": plan["format"], "status": "refused" if diagnostics else "verified",
            "scope": gain.GAIN_SCOPE, "capture": {key: meta[key] for key in (*identity_keys, *hash_keys)},
            "archiveIdentity": plan["archiveIdentity"], "presetIdentity": plan["presetIdentity"],
            "sdkVersion": plan["sdkVersion"], "route": plan["route"], "phases": reports,
            "matchedAfterReopen": exact, "untargetedSolo": solo, "diagnostics": diagnostics}, exports[0]


def compare_captures(first, second, plan, files, *, across_os=True):
    left, left_pcm = verify(first, plan, files)
    right, right_pcm = verify(second, plan, files)
    captures = [left, right]
    if any(row["status"] != "verified" for row in captures):
        raise ValueError("Both host captures must pass independently before comparison.")
    first_host, second_host = left["capture"], right["capture"]
    if across_os:
        if first_host["os"] == second_host["os"]:
            raise ValueError("A cross-OS comparison needs captures made on two different operating systems.")
        if first_host["instrumentExecutableSha256"] == second_host["instrumentExecutableSha256"]:
            raise ValueError("A cross-OS comparison requires distinct native instrument binaries.")
    elif first_host["host"].casefold() == second_host["host"].casefold():
        raise ValueError("A host comparison requires captures from different hosts.")
    if first_host["hostExecutableSha256"] == second_host["hostExecutableSha256"]:
        raise ValueError("Two distinct host executables are required for comparison.")
    # Both exports passed a numerical check against the same authored waveform.
    maximum = 0
    diagnostics = []
    for index, ((a,), (b,)) in enumerate(zip(
            struct.iter_unpack("<f", left_pcm), struct.iter_unpack("<f", right_pcm), strict=True)):
        error = abs(a - b)
        maximum = max(maximum, error)
        if error > TOLERANCE and not diagnostics:
            frame, channel = divmod(index, 2)
            diagnostics.append({"code": "REFERENCE.ISOLATED_GAIN_PCM_DIFFERS", "targetId": plan["route"]["targetNoteId"],
                                "frame": frame, "channel": channel,
                                "cause": "The paired PCM samples exceed the comparison tolerance."})
    return {"format": plan["format"], "scope": gain.GAIN_SCOPE, "comparison": "cross-os" if across_os else "different-hosts",
            "status": "matched" if maximum <= TOLERANCE else "pcm-differs",
            "captures": captures, "pcmByteEqual": left_pcm == right_pcm, "maxAbsoluteError": maximum,
            "absoluteTolerance": TOLERANCE, "diagnostics": diagnostics}


def verify_playback(directory, plan, files):
    offline, offline_pcm = verify(directory, plan, files)
    if offline["status"] != "verified":
        raise ValueError("Playback verification requires a matching offline capture from the same host.")
    playback = directory / "playback"
    meta = json.loads(WAVE.read_bounded(playback / "capture.json", 65536))
    for key in ("hostExecutableSha256", "instrumentExecutableSha256"):
        if meta[key] != offline["capture"][key]:
            raise ValueError("The playback binaries differ from the offline capture.")
    window = gain.PLAYBACK_FRAMES
    mix_reference = offline_pcm[:window * 8]
    _, solo = WAVE.float32_wave(WAVE.read_bounded(directory / "solo-second.wav", 2_000_000), 2, RATE)
    solo_reference = solo[:window * 8]
    reports, diagnostics, instances = {}, [], {}
    for phase in ("saved", "reopened"):
        facts = meta[phase]
        if facts["projectSha256"] != offline["phases"][phase]["projectSha256"]:
            raise ValueError("The captured playback project differs from the verified offline project.")
        if not isinstance(facts["device"], str) or not facts["device"].strip():
            raise ValueError("Record the observed playback device or software backend.")
        position = facts["observedPositionFrames"]
        if type(position) is not int or position < window:
            raise ValueError("The reported transport did not advance through the audition.")
        phase_reports, waveforms, phase_traces = {}, [], {}
        for note in plan["notes"]:
            label = note["instanceId"]
            prefix = playback / f"{phase}-{label}"
            trace = json.loads(WAVE.read_bounded(prefix.with_suffix(".json"), 1_000_000))
            phase_traces[label] = trace
        no_callbacks = [label for label, trace in phase_traces.items()
                        if trace["callbackTiming"]["blocks"] == [] and not trace["callbackTiming"]["omitted"]
                        and not trace["events"] and not trace["omitted"]
                        and trace["sampleRate"] == RATE and trace["callbackPcm"]["frames"] == 0
                        and trace["callbackPcm"]["activationFrames"] == 0 and trace["callbackPcm"]["written"] is True]
        if no_callbacks:
            for label in no_callbacks:
                sidecar = playback / f"{phase}-{label}.f32"
                if not sidecar.is_file() or sidecar.stat().st_size != 0:
                    raise ValueError("The callback-empty trace does not match its PCM sidecar.")
                diagnostics.append({"code": "REFERENCE.PLAYBACK_CALLBACKS_UNOBSERVED", "targetId": label,
                                    "phase": phase, "cause": "The instrument trace contains no playback callbacks."})
        for note in plan["notes"]:
            label = note["instanceId"]
            if label in no_callbacks:
                continue
            trace = phase_traces[label]
            target = note["noteId"] == plan["route"]["targetNoteId"]
            step = verify_trace(trace, note, plan["route"] if target else None)
            pcm = WAVE.read_bounded(playback / f"{phase}-{label}.f32", 4_194_304)
            raw, samples, timing = gain.playback_slice(trace, pcm)
            if not target and raw != solo_reference:
                raise ValueError("The untouched instrument output differs from the offline solo.")
            phase_reports[label] = {**timing, "pcmSha256": TRANSFER.digest(raw), "deliveredGain": step}
            waveforms.append(samples)
        if no_callbacks:
            reports[phase] = {"status": "observed-unavailable", "device": facts["device"],
                              "observedPositionFrames": position, "missing": no_callbacks, "instances": phase_reports}
            continue
        mix_error = max(abs(a + b - expected) for a, b, (expected,) in zip(
            *waveforms, struct.iter_unpack("<f", mix_reference), strict=True))
        if mix_error > TOLERANCE:
            raise ValueError("The sum of the instrument callbacks differs from the offline mix.")
        instances[phase] = {label: row["pcmSha256"] for label, row in phase_reports.items()}
        reports[phase] = {"status": "verified", "device": facts["device"], "observedPositionFrames": position,
                          "instances": phase_reports,
                          "mixMaxAbsoluteError": mix_error}
    identical = len(instances) == 2 and instances["saved"] == instances["reopened"]
    if not diagnostics and not identical:
        raise ValueError("The instrument callback PCM changed after reopening.")
    return {"format": plan["format"], "scope": gain.PLAYBACK_SCOPE, "capture": offline["capture"],
            "archiveIdentity": offline["archiveIdentity"], "sampleRateHz": RATE, "frameCount": window,
            "status": "observed-unavailable" if diagnostics else "verified",
            "matchedAfterReopen": identical, "phases": reports, "diagnostics": diagnostics}


def compare_playback(first, second, plan, files):
    left = verify_playback(first, plan, files)
    right = verify_playback(second, plan, files)
    first_host, second_host = left["capture"], right["capture"]
    if (first_host["host"].casefold() == second_host["host"].casefold()
            or first_host["hostExecutableSha256"] == second_host["hostExecutableSha256"]):
        raise ValueError("Playback comparison requires captures from two different hosts.")
    captures = [left, right]
    if any(row["status"] != "verified" for row in captures):
        return {"scope": gain.PLAYBACK_SCOPE, "status": "observed-unavailable", "captures": captures,
                "instancePcmByteEqual": None}
    reference, candidate = (row["phases"]["saved"]["instances"] for row in captures)
    difference = [label for label in reference if reference[label]["pcmSha256"] != candidate[label]["pcmSha256"]]
    return {"scope": gain.PLAYBACK_SCOPE, "status": "pcm-differs" if difference else "matched",
            "captures": captures, "instancePcmByteEqual": not difference,
            "diagnostics": [{"code": "REFERENCE.PLAYBACK_INSTANCE_PCM_DIFFERS", "targetId": label,
                             "cause": "The aligned playback PCM differs between the two hosts."} for label in difference]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--verify-capture", action="store_true", help="Check a single host's offline capture")
    mode.add_argument("--compare-captures", type=Path, metavar="OTHER_CAPTURE", help="Verify and compare captures from two OSes")
    mode.add_argument("--compare-hosts", type=Path, metavar="OTHER_CAPTURE", help="Verify and compare two independent hosts")
    mode.add_argument("--verify-playback", action="store_true", help="Check playback callbacks for a verified offline capture")
    mode.add_argument("--compare-playback", type=Path, metavar="OTHER_CAPTURE", help="Compare playback callbacks from two hosts")
    args = parser.parse_args()
    plan, files = fixture()
    try:
        if args.verify_capture:
            result, _ = verify(args.directory, plan, files)
            print(json.dumps(result, indent=2))
            return int(result["status"] != "verified")
        if args.verify_playback:
            result = verify_playback(args.directory, plan, files)
            print(json.dumps(result, indent=2))
            return int(result["status"] != "verified")
        if args.compare_playback:
            result = compare_playback(args.directory, args.compare_playback, plan, files)
            print(json.dumps(result, indent=2))
            return int(result["status"] != "matched")
        if args.compare_captures or args.compare_hosts:
            result = compare_captures(args.directory, args.compare_captures or args.compare_hosts, plan, files,
                                      across_os=args.compare_captures is not None)
            print(json.dumps(result, indent=2))
            return int(result["status"] != "matched")
        args.directory.mkdir()
        for name, data in files.items():
            (args.directory / name).write_bytes(data)
        (args.directory / "audition.json").write_bytes(json.dumps(plan, indent=2).encode("utf-8") + b"\n")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Isolated gain audition failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
