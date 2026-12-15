# SPDX-License-Identifier: MIT
"""Verify CLAP MIDI 2.0 dialect, timed UMP and PCM in paired host captures."""

from argparse import ArgumentParser
from bisect import bisect_right
from hashlib import file_digest
from importlib import import_module
from itertools import accumulate, zip_longest
import json
import os
from pathlib import Path
import re
import shutil
import struct
from zipfile import BadZipFile, ZipFile

ump = import_module("check-addressed-note-ump-route")
native = ump.native
MIDI2_DIALECT = 8
CLIP_LIMIT = 4096
MIDI1_CONTROL_SCOPE = "native-midi1-control"


def diagnostic(code, pointer, cause, **details):
    return {"code": code, "targetId": "lead", "pointer": pointer, "cause": cause, **details}


def check_callback_offset(event, index, ends, diagnostics, dialect, message_name):
    captured_frame, offset = event["frame"], event["offset"]
    if type(captured_frame) is not int or type(offset) is not int:
        raise ValueError("Expected integer event and callback frame coordinates.")
    block_index = bisect_right(ends, captured_frame)
    block_start = ends[block_index - 1] if block_index else 0
    if not 0 <= captured_frame < ends[-1] or captured_frame - block_start != offset:
        diagnostics.append(diagnostic(f"CLAP_{dialect}_CALLBACK_OFFSET_MISMATCH", f"/events/{index}/offset",
                                      f"The {message_name} offset does not locate its frame in the recorded callback.",
                                      callbackIndex=block_index, callbackStartFrame=block_start,
                                      capturedFrame=captured_frame, observedOffset=offset))


def inspect(expected, trace, pcm_path, *, callback_origin=None):
    plugin = trace["noteDialects"]["plugin"]
    if (trace["sampleRate"] != native.RATE or trace["omitted"] != 0
            or plugin not in (MIDI2_DIALECT, MIDI2_DIALECT | 2)):
        raise ValueError("Expected an untruncated 48 kHz trace from the MIDI 2.0 reference instrument.")
    host = trace["noteDialects"]["host"]
    if host is not None and (type(host) is not int or not 0 <= host < 2**32):
        raise ValueError("Expected an unsigned CLAP host dialect mask or an absent declaration.")
    blocks = trace["callbackTiming"]["blocks"]
    if (trace["callbackTiming"]["omitted"] != 0 or not blocks
            or any(type(frames) is not int or frames < 1 or type(elapsed) is not int or elapsed < 0
                   or type(status) is not int or not 0 <= status <= 4
                   for frames, elapsed, status in blocks)):
        raise ValueError("Expected complete CLAP callback timing rows.")
    ends = list(accumulate(row[0] for row in blocks))
    diagnostics = []
    if host is None:
        diagnostics.append(diagnostic("CLAP_HOST_DIALECT_UNKNOWN", "/noteDialects/host",
                                      "The host did not report its CLAP note dialects."))
    elif not host & MIDI2_DIALECT:
        diagnostics.append(diagnostic("CLAP_HOST_MIDI2_UNADVERTISED", "/noteDialects/host",
                                      "The host did not advertise MIDI 2.0 for the plug-in note port.", actual=host))

    ump_rows = [(index, event) for index, event in enumerate(trace["events"]) if event["type"] == 12]
    other_types = sorted({event["type"] for event in trace["events"] if event["type"] != 12})
    observed = []
    origins = set()
    midi1 = []
    for index, event in enumerate(trace["events"]):
        if event["type"] != 10:
            continue
        message = event["midi"]
        if (event["port"] != 0 or len(message) != 3 or type(message[0]) is not int
                or not 0x80 <= message[0] <= 0xff
                or any(type(value) is not int or not 0 <= value <= 127 for value in message[1:])):
            raise ValueError("Expected a MIDI 1.0 message on CLAP port zero.")
        check_callback_offset(event, index, ends, diagnostics, "MIDI1", "MIDI 1.0 message")
        midi1.append({"frame": event["frame"], "offset": event["offset"], "bytes": message})
    for index, event in ump_rows:
        captured_frame = event["frame"]
        words = event["ump"]
        if (event["port"] != 0 or len(words) != 4 or any(type(word) is not int or not 0 <= word < 2**32 for word in words)
                or words[2:] != [0, 0] or type(captured_frame) is not int):
            raise ValueError("The MIDI 2.0 fixture requires two UMP words on CLAP port zero.")
        frame = (native.clap_timeline_frame(event, native.RATE) if callback_origin is None
                 else captured_frame - callback_origin)
        observed.append((frame, *words[:2]))
        origins.add(captured_frame - frame)
        check_callback_offset(event, index, ends, diagnostics, "MIDI2", "UMP")
    if not ump_rows:
        code = "CLAP_MIDI2_CONVERTED_OR_OTHER_DIALECT" if other_types else "CLAP_MIDI2_DELIVERY_ABSENT"
        diagnostics.append(diagnostic(code, "/events", "The expected UMP did not reach the callback.",
                                      observedEventTypes=other_types))
    else:
        if other_types:
            diagnostics.append(diagnostic("CLAP_MIDI2_MIXED_DELIVERY", "/events",
                                          "An unexpected note or MIDI event dialect accompanied the UMP.",
                                          observedEventTypes=other_types))
        if observed != expected:
            first = next(index for index, pair in enumerate(zip_longest(expected, observed)) if pair[0] != pair[1])
            pointer = f"/events/{ump_rows[first][0]}" if first < len(ump_rows) else "/events"
            diagnostics.append(diagnostic("CLAP_MIDI2_DELIVERY_MISMATCH", pointer,
                                          "The timed UMP sequence differs from the audition.",
                                          packetIndex=first,
                                          expected=expected[first] if first < len(expected) else None,
                                          actual=observed[first] if first < len(observed) else None))
        if len(origins) != 1:
            diagnostics.append(diagnostic("CLAP_MIDI2_ORIGIN_MISMATCH", "/events",
                                          "The UMP events imply more than one project origin.",
                                          observedOrigins=sorted(origins)))
    if any(status == 0 for _, _, status in blocks):
        diagnostics.append(diagnostic("CLAP_PROCESS_REFUSED", "/callbackTiming/blocks",
                                      "At least one plug-in process callback returned an error."))

    result = {"status": "refused" if diagnostics else "matched", "hostDialects": host, "pluginDialects": plugin,
              "callbackCount": len(blocks), "callbackFrames": ends[-1],
              "observedPackets": observed, "diagnostics": diagnostics}
    if midi1:
        result["observedMidi1"] = midi1
    if observed == expected and len(origins) == 1:
        (origin,) = origins
        end = origin + native.FRAMES
        descriptor = trace["callbackPcm"]
        pcm = native.pcm_reader.read_callback_pcm(pcm_path, descriptor)
        if descriptor["frames"] != ends[-1]:
            raise ValueError("The callback timing rows and PCM cover different frame counts.")
        if origin < 0 or end * 8 > len(pcm):
            raise ValueError("The callback PCM does not contain the entire audition.")
        aligned = pcm[origin * 8:end * 8]
        reference = ((sample / 8, sample / 8) for (sample,) in ump.expected_signal())
        measurement = native.playback.check_signal(reference, struct.iter_unpack("<ff", aligned), ump.TOLERANCE / 8)
        result["pcm"] = {**measurement, "identity": native.playback.identify(aligned)}
        if measurement["firstDifference"] is not None:
            diagnostics.append(diagnostic("CLAP_MIDI2_PCM_MISMATCH", "/callbackPcm",
                                          "The callback signal differs from the addressed-note reference."))
            result["status"] = "refused"
    return result


def inspect_pair(expected, before, reopened):
    before, reopened = (inspect(expected, json.loads(native.read_bounded(path, 256_000)), pcm)
                        for path, pcm in (before, reopened))
    accepted = before["status"] == reopened["status"] == "matched"
    matched = accepted and before["pcm"]["identity"] == reopened["pcm"]["identity"]
    result = {"status": "matched" if matched else "refused", "before": before, "reopened": reopened}
    if accepted and not matched:
        result["diagnostics"] = [diagnostic("CLAP_MIDI2_REOPEN_PCM_BYTES_CHANGED", "/reopened/pcm",
                                            "The two callback renders differ byte for byte.")]
    return result


def inspect_saved_clip(project, member, clip, expected):
    """Compare a named stored clip without extracting or executing project contents."""
    with project.open("rb") as source:
        with ZipFile(source) as package:
            entries = [entry for entry in package.infolist() if entry.filename == member]
            if len(entries) != 1 or entries[0].is_dir():
                raise ValueError("Expected exactly one project member at the supplied clip path.")
            entry = entries[0]
            if entry.file_size > CLIP_LIMIT or entry.flag_bits & 1:
                raise ValueError("The saved Clip File is encrypted or exceeds the audition size limit.")
            with package.open(entry) as stream:
                stored = stream.read(CLIP_LIMIT + 1)
        if len(stored) > CLIP_LIMIT:
            raise ValueError("The saved Clip File exceeds the audition size limit.")
        try:
            ump.verify_clip_packets(stored, expected)
        except ump.ClipPacketMismatch as error:
            error.diagnostic["memberPath"] = member
            raise
        source.seek(0)
        identity = {"byteLength": os.fstat(source.fileno()).st_size, "sha256": file_digest(source, "sha256").hexdigest()}
    return identity, {"member": member, "identity": native.playback.identify(stored),
                      "packetCount": len(expected), "sameBytesAsInputClip": stored == clip}


class CaptureBindingError(ValueError):
    def __init__(self, code, pointer, cause):
        super().__init__(cause)
        self.diagnostic = diagnostic(code, pointer, cause)


def verify_reopen_binding(receipt, project, host_binary, module, before, reopened):
    """Verify capture-operator claims against the supplied project and recordings."""
    def require(condition, code, pointer, cause):
        if not condition:
            raise CaptureBindingError(code, pointer, cause)

    def match(record, name, expected, pointer):
        actual = record.get(name)
        require(type(actual) is dict and type(actual.get("byteLength")) is int and actual == expected,
                "CLAP_REOPEN_ARTIFACT_MISMATCH", pointer + "/" + name,
                "The capture receipt identifies different artifact bytes.")

    require(type(receipt) is dict and receipt.get("format") == "OSTF-ClapMidi2ReopenCapture-1",
            "CLAP_REOPEN_RECEIPT_INVALID", "/format", "Expected a versioned MIDI 2.0 reopen capture receipt.")
    host = receipt.get("host")
    host_keys = {"name", "version", "os", "architecture"}
    require(type(host) is dict and host_keys <= host.keys() and
            all(isinstance(host[key], str) and host[key].strip() and host[key].isprintable() for key in host_keys),
            "CLAP_REOPEN_RECEIPT_INVALID", "/host", "Record the receiving host name, version, OS and architecture.")
    match(receipt, "project", project, "")
    binaries = {}
    for field, path in (("hostBinary", host_binary), ("module", module)):
        identity = receipt.get(field)
        require(type(identity) is dict and identity.keys() == {"byteLength", "sha256"} and
                type(identity["byteLength"]) is int and identity["byteLength"] > 0 and
                isinstance(identity["sha256"], str) and re.fullmatch(r"[0-9a-f]{64}", identity["sha256"]),
                "CLAP_REOPEN_RECEIPT_INVALID", "/" + field, "Record the exact binary identity.")
        if path is not None:
            match(receipt, field, native.playback.binary_identity(path), "")
        binaries[field] = identity
    observations = receipt.get("observations")
    require(type(observations) is dict, "CLAP_REOPEN_RECEIPT_INVALID", "/observations",
            "Record observations from before save and from reopen.")
    sessions = []
    for phase, (trace, pcm), action in (("before", before, "before-save"),
                                        ("reopened", reopened, "opened-saved-project")):
        pointer = "/observations/" + phase
        row = observations.get(phase)
        require(type(row) is dict and row.get("action") == action, "CLAP_REOPEN_RECEIPT_INVALID", pointer,
                "Record how the corresponding host session obtained its project.")
        match(row, "project", project, pointer)
        match(row, "trace", native.playback.binary_identity(trace), pointer)
        match(row, "pcm", native.playback.binary_identity(pcm), pointer)
        session = row.get("sessionId")
        require(isinstance(session, str) and session.strip() and session.isprintable() and session not in sessions,
                "CLAP_REOPEN_SESSION_INVALID", pointer + "/sessionId",
                "Use a distinct reported session for each observation.")
        sessions.append(session)
    return {"scope": "operator-reported-save-reopen", "host": host, "sessions": sessions,
            "binaries": binaries, "binaryVerification": "supplied-bytes" if host_binary else "receipt-only"}


def replay_reopen_evidence(directory, retain=None, *, host_binary=None, module=None):
    """Replay a portable capture set without redistributing host or plug-in executables."""
    files = ("capture.json", "intent.midi2", "saved.project", "before/notes-0.json", "before/notes-0.f32",
             "reopened/notes-0.json", "reopened/notes-0.f32")
    paths = {name: directory / name for name in files}
    root = directory.resolve(strict=True)
    if any(path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root)
           for path in paths.values()):
        raise ValueError("Expected regular files for the project and both MIDI 2.0 recordings.")
    receipt = json.loads(native.read_bounded(paths["capture.json"], 16384))
    member = receipt.get("projectClipMember") if isinstance(receipt, dict) else None
    if not isinstance(member, str) or not member.strip():
        raise CaptureBindingError("CLAP_REOPEN_RECEIPT_INVALID", "/projectClipMember",
                                  "Record the member path of the saved MIDI 2.0 Clip File.")
    clip = native.read_bounded(paths["intent.midi2"], CLIP_LIMIT)
    expected, _ = ump.prepare((ump.mpe.HERE / "stacked-notes.ostf").read_bytes())
    ump.verify_clip_packets(clip, expected)
    project, project_clip = inspect_saved_clip(paths["saved.project"], member, clip, expected)
    before = paths["before/notes-0.json"], paths["before/notes-0.f32"]
    reopened = paths["reopened/notes-0.json"], paths["reopened/notes-0.f32"]
    binding = verify_reopen_binding(receipt, project, host_binary, module, before, reopened)
    result = inspect_pair(expected, before, reopened)
    result.update(clip=native.playback.identify(clip), project=project, projectClip=project_clip,
                  captureBinding=binding)
    if retain is not None and result["status"] == "matched":
        retain.mkdir()
        for name, path in paths.items():
            target = retain / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
    return result


def replay_contrast(directory, retain=None, *, score=None):
    """Verify a reference delivery and an independent host's unadvertised, absent delivery."""
    files = ["intent.midi2", "captured.rpp"]
    if score is None:
        score = (ump.mpe.HERE / "stacked-notes.ostf").read_bytes()
    expected, _ = ump.prepare(score)
    clip = native.read_bounded(directory / files[0], CLIP_LIMIT)
    ump.verify_clip_packets(clip, expected, allow_legacy_capture_clock=True)
    result = {"clip": native.playback.identify(clip),
              "project": native.playback.binary_identity(directory / files[1])}
    for case in ("reference", "independent"):
        pairs = []
        sidecars = {}
        for phase in ("before", "reopened"):
            prefix = f"{case}/{phase}/notes-0"
            names = [f"{prefix}.json", f"{prefix}.f32"]
            files.extend(names)
            trace, pcm = (directory / name for name in names)
            descriptor = json.loads(native.read_bounded(trace, 256_000))["callbackPcm"]
            sidecars[phase] = native.playback.identify(native.pcm_reader.read_callback_pcm(pcm, descriptor))
            pairs.append((trace, pcm))
        result[case] = inspect_pair(expected, *pairs)
        result[case]["sidecars"] = sidecars
    if result["reference"]["status"] != "matched":
        raise ValueError("The reference host did not reproduce the timed UMP and PCM.")
    for phase in ("before", "reopened"):
        codes = [item["code"] for item in result["independent"][phase]["diagnostics"]]
        if codes != ["CLAP_HOST_MIDI2_UNADVERTISED", "CLAP_MIDI2_DELIVERY_ABSENT"]:
            raise ValueError(f"The independent {phase} capture differs from the absent-delivery control.")
    if retain is not None:
        retain.mkdir(parents=True)
        for name in files:
            target = retain / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(directory / name, target)
    return result


def replay_midi1_control(directory, retain=None):
    """Check an independently authored MIDI 1.0 control that delivers a different dialect."""
    inputs = {}
    limits = {"host.json": 16384, "project.native": 1_048_576,
              "before.json": 256_000, "reopened.json": 256_000}
    for name, limit in limits.items():
        path = directory / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected a regular MIDI 1.0 control artifact: {name}.")
        inputs[name] = native.read_bounded(path, limit)

    receipt = json.loads(inputs["host.json"])
    host = receipt["host"]
    if (receipt["scope"] != MIDI1_CONTROL_SCOPE or not isinstance(host, dict)
            or host.keys() != {"name", "version", "os", "architecture", "driver"}
            or not all(isinstance(value, str) and value.strip() and value.isprintable() for value in host.values())):
        raise ValueError("Expected the scoped host description for a native MIDI 1.0 control.")
    binaries = {key: receipt[key] for key in ("hostBinary", "module")}
    if any(type(value) is not dict or value.keys() != {"sha256", "byteLength"}
           or type(value["byteLength"]) is not int or value["byteLength"] <= 0
           or not re.fullmatch(r"[0-9a-f]{64}", value["sha256"]) for value in binaries.values()):
        raise ValueError("Expected recorded host and module binary identities.")
    project_identity = native.playback.identify(inputs["project.native"])
    if not inputs["project.native"] or receipt["savedProject"] != project_identity:
        raise ValueError("The native MIDI 1.0 control project differs from its receipt.")

    expected, _ = ump.prepare((ump.mpe.HERE / "stacked-notes.ostf").read_bytes())
    phases = {}
    for phase in ("before", "reopened"):
        trace = inputs[f"{phase}.json"]
        trace_identity = native.playback.identify(trace)
        if trace_identity != receipt["observations"][phase]:
            raise ValueError(f"The {phase} MIDI 1.0 control trace differs from its receipt.")
        decoded = json.loads(trace)
        if any(type(event["type"]) is not int or event["type"] != 10 for event in decoded["events"]):
            raise ValueError(f"The {phase} control trace contains an event other than MIDI 1.0.")
        observation = inspect(expected, decoded, None)
        codes = {item["code"] for item in observation["diagnostics"]}
        allowed = {"CLAP_HOST_DIALECT_UNKNOWN", "CLAP_HOST_MIDI2_UNADVERTISED", "CLAP_PROCESS_REFUSED",
                   "CLAP_MIDI2_CONVERTED_OR_OTHER_DIALECT"}
        messages = observation.get("observedMidi1", [])
        held = set()
        paired = False
        last_frame = -1
        for row in messages:
            if row["frame"] < last_frame:
                raise ValueError(f"The {phase} MIDI 1.0 messages are out of callback order.")
            last_frame = row["frame"]
            status, key, velocity = row["bytes"]
            note = (status & 15, key)
            if status >> 4 == 9 and velocity > 0:
                held.add(note)
            elif (status >> 4 == 8 or (status >> 4 == 9 and velocity == 0)) and note in held:
                paired = True
                held.remove(note)
        if (observation["status"] != "refused" or observation["observedPackets"]
                or "CLAP_MIDI2_CONVERTED_OR_OTHER_DIALECT" not in codes or not codes <= allowed
                or not paired):
            raise ValueError(f"Expected located MIDI 1.0 note messages and absent UMP in the {phase} control.")
        phases[phase] = {**observation, "trace": trace_identity}
    if ([event["bytes"] for event in phases["before"]["observedMidi1"]]
            != [event["bytes"] for event in phases["reopened"]["observedMidi1"]]):
        raise ValueError("The MIDI 1.0 control delivered a different message sequence after reopen.")
    if retain is not None:
        retain.mkdir()
        for name, data in inputs.items():
            (retain / name).write_bytes(data)
    return {"scope": MIDI1_CONTROL_SCOPE, "status": "observed", "host": host, "binaries": binaries,
            "project": project_identity, "phases": phases}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path, nargs="?")
    parser.add_argument("--project", type=Path, help="Saved project associated with the observations")
    parser.add_argument("--project-clip-member", metavar="ZIP_PATH",
                        help="Verify the timed Clip File at this member of --project before checking callbacks")
    parser.add_argument("--before", type=Path, nargs=2, metavar=("TRACE", "PCM"))
    parser.add_argument("--reopened", type=Path, nargs=2, metavar=("TRACE", "PCM"))
    parser.add_argument("--callback-render", type=Path, nargs=2, metavar=("TRACE", "PCM"),
                        help="Verify one host-library render without requiring DAW transport")
    parser.add_argument("--callback-origin", type=int,
                        help="Known activation frame where offline audition frame zero starts (default 0)")
    replay = parser.add_mutually_exclusive_group()
    replay.add_argument("--contrast", type=Path, help="Replay a reference pair and an independent refusal pair")
    replay.add_argument("--midi1-control", type=Path, help="Replay a native MIDI 1.0 delivery control")
    replay.add_argument("--reopen-evidence", type=Path, help="Replay a project and two bound MIDI 2.0 captures")
    parser.add_argument("--retain", type=Path, help="Copy verified replay inputs to a new directory")
    parser.add_argument("--capture-receipt", type=Path,
                        help="Bind both observations to the saved project and exact host and plug-in binaries")
    parser.add_argument("--host-binary", type=Path)
    parser.add_argument("--module", type=Path)
    args = parser.parse_args()
    if args.reopen_evidence:
        if any((args.capture_receipt, args.clip, args.project, args.project_clip_member, args.before,
                args.reopened, args.callback_render)) or args.callback_origin is not None:
            parser.error("A reopen evidence directory cannot be combined with direct capture arguments.")
        if bool(args.host_binary) != bool(args.module):
            parser.error("Provide both local binaries to verify their bytes.")
    elif args.contrast or args.midi1_control:
        if any((args.clip, args.project, args.project_clip_member, args.before, args.reopened,
                args.callback_render, args.capture_receipt, args.host_binary, args.module)) or args.callback_origin is not None:
            parser.error("Replay cannot be combined with direct capture arguments.")
    elif any((args.capture_receipt, args.host_binary, args.module)) and not all(
            (args.capture_receipt, args.host_binary, args.module, args.project_clip_member,
             args.project, args.before, args.reopened)):
        parser.error("Capture receipt verification requires both binaries, a saved clip member and both callback pairs.")
    elif args.callback_render:
        if (not args.clip or any((args.project, args.project_clip_member, args.before, args.reopened, args.retain))
                or (args.callback_origin is not None and args.callback_origin < 0)):
            parser.error("A callback-only render requires a clip, one trace/PCM pair and a nonnegative origin.")
    elif args.callback_origin is not None:
        parser.error("--callback-origin requires --callback-render.")
    elif args.retain or not args.clip or bool(args.before) != bool(args.reopened):
        parser.error("Supply a clip and both callback pairs, a saved clip member, or a replay mode.")
    elif (args.project_clip_member and not args.project) or (not args.before and not args.project_clip_member):
        parser.error("A saved clip check requires both --project and --project-clip-member.")
    try:
        if args.reopen_evidence:
            result = replay_reopen_evidence(args.reopen_evidence, args.retain,
                                            host_binary=args.host_binary, module=args.module)
            print(json.dumps(result, indent=2))
            return int(result["status"] != "matched")
        if args.contrast:
            print(json.dumps(replay_contrast(args.contrast, args.retain), indent=2))
            return 0
        if args.midi1_control:
            print(json.dumps(replay_midi1_control(args.midi1_control, args.retain), indent=2))
            return 0
        clip = native.read_bounded(args.clip, CLIP_LIMIT)
        expected = ump.prepare((ump.mpe.HERE / "stacked-notes.ostf").read_bytes())[0]
        ump.verify_clip_packets(clip, expected)
        if args.callback_render:
            trace_path, pcm_path = args.callback_render
            origin = args.callback_origin or 0
            trace = json.loads(native.read_bounded(trace_path, 256_000))
            result = inspect(expected, trace, pcm_path, callback_origin=origin)
            result.update(scope="callback-render-only", callbackOrigin=origin, clip=native.playback.identify(clip))
            print(json.dumps(result, indent=2))
            return int(result["status"] != "matched")
        project = member = None
        if args.project_clip_member:
            project, member = inspect_saved_clip(args.project, args.project_clip_member, clip, expected)
        elif args.project:
            project = native.playback.binary_identity(args.project)
        binding = (verify_reopen_binding(json.loads(native.read_bounded(args.capture_receipt, 16384)),
                                         project, args.host_binary, args.module, args.before, args.reopened)
                   if args.capture_receipt else None)
        result = (inspect_pair(expected, args.before, args.reopened) if args.before
                  else {"status": "matched", "scope": "stored-clip-only"})
        result["clip"] = native.playback.identify(clip)
        if binding is not None:
            result["captureBinding"] = binding
        if project is not None:
            result["project"] = project
        if member is not None:
            result["projectClip"] = member
    except (ump.ClipPacketMismatch, CaptureBindingError) as error:
        parser.exit(2, json.dumps(error.diagnostic) + "\n")
    except (BadZipFile, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"Could not verify the MIDI 2.0 callback capture: {error}\n")
    print(json.dumps(result, indent=2))
    return int(result["status"] != "matched")


if __name__ == "__main__":
    raise SystemExit(main())
