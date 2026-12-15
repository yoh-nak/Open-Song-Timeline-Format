# SPDX-License-Identifier: MIT
"""Recheck preservation and delivery separately in a saved CLAP bend contrast."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isclose, isfinite
from pathlib import Path
from struct import iter_unpack, pack
import sys

wave = import_module("check-retained-dawproject-capture")
sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
from check_stacked_note_daw import clap_timeline_frame, read_bounded

RATE = 48_000
FRAMES = 10_000
NOTES = [(0, 187, 1, 69, 64), (96, 168, 2, 69, 96)]
BENDS = [(144, 2, "PitchBend", 8191), (168, 2, "PitchBend", -8192), (180, 2, "PitchBend", 0)]
PLUGINS = {"midi": "clap:org.ostf.portable-dsp.sine-poly-preview",
           "native": "clap:org.ostf.portable-dsp.sine-clap-notes-preview"}


def midi_fixture():
    events = []
    for tick, duration, channel, pitch, velocity in NOTES:
        events.extend(((tick, 0x90 | channel, pitch, velocity),
                       (tick + duration, 0x80 | channel, pitch, 64)))
    for tick, channel, _, bend in BENDS:
        value = bend + 8192
        events.append((tick, 0xE0 | channel, value & 127, value >> 7))
    track = bytearray(b"\x00\xff\x03\x04Bend\x00\xff\x51\x03\x07\xa1\x20")
    previous = 0
    for tick, *message in sorted(events):
        track.extend(bytes((tick - previous, *message)))
        previous = tick
    track.extend(b"\x00\xff\x2f\x00")
    return pack(">4sIHHH4sI", b"MThd", 6, 0, 1, 960, b"MTrk", len(track)) + track


def check_project(raw, name, plugin):
    project = json.loads(raw)
    [track] = project["tracks"]
    [playlist] = track["playlists"]
    [clip] = playlist["clips"]
    sequence = clip["content"]["Midi"]["sequence"]
    notes = [tuple(note[key] for key in ("start", "length", "channel", "pitch", "velocity"))
             for note in sequence["notes"]]
    bends = [tuple(bend[key] for key in ("tick", "channel", "kind", "value")) for bend in sequence["ctrls"]]
    if (project["sample_rate"] != RATE or project["tempo"]["tempos"] != [{"tick": 0, "bpm": 120}]
            or clip["start"] != 0 or track["instrument"]["plugin"] != plugin or notes != NOTES or bends != BENDS):
        raise ValueError(f"{name} did not preserve the expected notes, bend values or receiver.")
    return sha256(raw).hexdigest()


def check_trace(raw, name, route):
    trace = json.loads(raw)
    if trace["sampleRate"] != RATE or trace["omitted"] != 0:
        raise ValueError(f"{name} is an incomplete CLAP trace.")
    events = []
    for event in trace["events"]:
        frame = clap_timeline_frame(event, RATE)
        if frame >= FRAMES:
            continue
        if event["port"] != 0:
            raise ValueError("The fixture uses CLAP note port zero.")
        if route == "midi" and event["type"] == 10:
            if frame == 0 and event["midi"] == [176, 121, 0]:
                continue
            events.append((frame, *event["midi"]))
        elif route == "native" and event["type"] in (0, 1):
            events.append((frame, event["type"], event["noteId"], event["channel"],
                           event["key"], event["value"]))
        else:
            raise ValueError(f"{route} delivered a different event dialect or expression.")
    if route == "midi":
        expected = [(0, 144, 69, 64), (2400, 128, 69, 0), (2400, 144, 69, 96),
                    (3600, 224, 127, 127), (4200, 224, 0, 0), (4500, 224, 0, 64), (4675, 128, 69, 0)]
        if events != expected:
            raise ValueError("The MIDI delivery differs from the observed single-channel route.")
    else:
        expected = [(0, 0, 69, 64 / 127), (2400, 1, 69, 0),
                    (2400, 0, 69, 96 / 127), (4675, 1, 69, 0)]
        if len(events) != len(expected):
            raise ValueError("The native delivery differs from the observed note-only route.")
        for (frame, kind, _, channel, pitch, value), (at, typ, key, gain) in zip(events, expected, strict=True):
            if (frame, kind, channel, pitch) != (at, typ, 0, key) or not isclose(value, gain, abs_tol=1e-9):
                raise ValueError("The native delivery differs from the observed note-only route.")
        first, second = events[0][2], events[2][2]
        if min(first, second) < 0 or first == second or [event[2] for event in events] != [first, first, second, second]:
            raise ValueError("The recorded native note IDs do not pair their note on and off events.")
    return sha256(raw).hexdigest()


def verify(root, retained=None):
    files = {}

    def capture(name, limit, source=None):
        raw = read_bounded(root / name if source is None else source, limit)
        files[name] = raw
        return raw

    source = capture("bend.mid", 4096)
    if source != midi_fixture():
        raise ValueError("Expected the exact two-channel SMF input.")
    result = {}
    for route, plugin in PLUGINS.items():
        projects, traces, audio = {}, {}, {}
        for phase, state in (("first", "saved"), ("reopen", "reopened")):
            project = f"{route}-{state}.transit"
            projects[phase] = check_project(capture(project, 1_000_000), project, plugin)
            trace_dir = f"{route}-{phase}-bounce/trace"
            [trace] = sorted((root / trace_dir).glob("notes-*.json"))
            trace_name = f"{trace_dir}/notes-capture.json"
            traces[phase] = check_trace(capture(trace_name, 1_000_000, trace), trace_name, route)
            frames, pcm = wave.float32_wave(capture(f"{route}-{phase}.wav", 100_000), 2)
            samples = [sample for (sample,) in iter_unpack("<f", pcm)]
            if frames != FRAMES or not all(map(isfinite, samples)) or not any(samples):
                raise ValueError("Expected a complete finite, non-silent 10000-frame bounce.")
            audio[phase] = pcm
        if audio["first"] != audio["reopen"]:
            raise ValueError(f"The {route} route changed after reopening.")
        result[route] = {"projectSha256": projects, "traceSha256": traces,
                         "pcmSha256": sha256(audio["first"]).hexdigest(),
                         "diagnosticCodes": ["host-channel-collapse", "note-end-timing-changed",
                                             *(["tuning-not-delivered"] if route == "native" else [])]}
    if retained is not None:
        retained.mkdir()
        for name, data in files.items():
            destination = retained / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
    return {"status": "verified-delivery-loss", "sampleRateHz": RATE, "frames": FRAMES,
            "inputSha256": sha256(source).hexdigest(),
            "savedNoteOffFrames": [4675, 6600], "deliveredNoteOffFrames": [2400, 4675],
            "savedDataPreserved": True, "routes": result,
            "capabilities": {"savedMidiReadback": "preserved", "addressedPlayback": "observed-loss",
                             "nativeTuningDelivery": "not-observed"}}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("capture", nargs="?", type=Path)
    group.add_argument("--write-midi", type=Path, help="Write the original SMF fixture to a new file")
    parser.add_argument("--retain", type=Path, help="Copy only verified inputs into a new directory")
    args = parser.parse_args()
    if args.write_midi and args.retain:
        parser.error("--retain requires a capture directory.")
    try:
        if args.write_midi:
            with args.write_midi.open("xb") as stream:
                stream.write(midi_fixture())
        else:
            print(json.dumps(verify(args.capture, args.retain), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify channel-bend contrast: {error}\n")
