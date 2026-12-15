# SPDX-License-Identifier: MIT
"""Compare the bounded, constant-tempo addressed audition before and after a DAW save."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from importlib import import_module
from itertools import zip_longest
import json
from pathlib import Path
import struct


ump = import_module("check-addressed-note-ump-route")
native = ump.native
VOICE_STATUS = {8, 9, 10, 15}
PACKET_SIZES = {0: 1, 4: 2, 13: 4, 15: 4}
CAPTURE_CLIPS = ("source.midi2", "before.midi2", "reopened.midi2", "retargeted.midi2")


def decode(data):
    if not data.startswith(ump.CLIP_MAGIC) or len(data) % 4:
        raise ValueError("Expected a MIDI 2.0 Clip File.")
    words = tuple(word for (word,) in struct.iter_unpack(">I", data[len(ump.CLIP_MAGIC):]))
    tick = offset = 0
    ppq = tempo = end = None
    started = False
    performance = []
    clip_name = []
    while offset < len(words):
        word = words[offset]
        size = PACKET_SIZES.get(word >> 28, 0)
        packet = words[offset:offset + size]
        if not size or len(packet) != size:
            raise ValueError(f"Unsupported or truncated packet at word {offset}.")
        offset += size
        if word & ~ump.DELTA_MASK == ump.DELTA:
            tick += word & ump.DELTA_MASK
        elif word >> 16 == 0x0030 and not started and tick == 0 and ppq is None:
            ppq = word & 0xffff
        elif word & 0xf0ffffff == 0xd0100000 and tick == 0:
            if not packet[1] or (tempo is not None and tempo != packet[1]):
                raise ValueError("Expected one consistent initial tempo.")
            tempo = packet[1]
        elif packet == (ump.START_CLIP, 0, 0, 0) and not started and tick == 0 and ppq and tempo:
            started = True
        elif packet == (ump.END_CLIP, 0, 0, 0) and started and offset == len(words):
            end = tick
        elif word >> 28 == 13 and word & 0x0030ffff == 0x00000103:
            clip_name.append([tick, *packet])
        elif word >> 28 == 13 and word & 0xf0ffffff in (0xd0100001, 0xd0100005) and tick == 0:
            continue
        elif word >> 28 == 4 and started:
            performance.append((tick, *packet))
        else:
            raise ValueError(f"Unsupported packet in the audition at word {offset - size}.")
    if end is None:
        raise ValueError("Expected a complete, constant-tempo audition.")
    return ppq, tempo, end, performance, clip_name


def frames(tick, ppq, tempo):
    return Fraction(tick * tempo * native.RATE, ppq * 100_000_000)


def packet_location(frame, header, path, index):
    target = {"group": (header >> 24) & 15, "channel": 1 + ((header >> 16) & 15)}
    target_id = f"group-{target['group']}-channel-{target['channel']}"
    if (header >> 20) & 15 in VOICE_STATUS:
        target["noteIndex"] = (header >> 8) & 127
        target_id = f"note-index-{target['noteIndex']}"
    return {"pointer": f"/{path}/{index}", "frame": str(frame), "targetId": target_id, "target": target}


def packet_losses(expected, exported):
    management = 15

    def note_management(sequence):
        by_index = defaultdict(list)
        for index, packet in enumerate(sequence):
            _, header, _ = packet
            if (header >> 20) & 15 == management:
                by_index[(header >> 8) & 127].append((index, packet))
        return by_index

    source, output = note_management(expected), note_management(exported)
    diagnostics = []
    for note_index in sorted(source.keys() | output.keys()):
        for want, got in zip_longest(source.get(note_index, []), output.get(note_index, [])):
            if want is not None and got is not None and want[1] == got[1]:
                continue
            index, (frame, header, _) = want if want is not None else got
            change, cause = (
                ("ADDED", "The export added a Per-Note Management packet.") if want is None else
                ("OMITTED", "The export omitted a Per-Note Management packet.") if got is None else
                ("CHANGED", "The export changed the Per-Note Management time, route or data.")
            )
            diagnostics.append({"code": f"UMP_NOTE_MANAGEMENT_{change}",
                                **packet_location(frame, header, "sourcePackets" if want else "exportedPackets", index),
                                "cause": cause,
                                **({"expected": [str(want[1][0]), *want[1][1:]]} if want else {}),
                                **({"actual": [str(got[1][0]), *got[1][1:]]} if got else {})})

    def extra_packets(sequence, other, *, added):
        remaining = Counter(packet for packet in other if (packet[1] >> 20) & 15 not in VOICE_STATUS)
        for index, packet in enumerate(sequence):
            frame, header, value = packet
            if (header >> 20) & 15 in VOICE_STATUS:
                continue
            if remaining[packet]:
                remaining[packet] -= 1
                continue
            diagnostics.append({"code": "UMP_CHANNEL_PACKET_ADDED" if added else "UMP_CHANNEL_PACKET_OMITTED",
                                **packet_location(frame, header, "exportedPackets" if added else "sourcePackets", index),
                                "cause": "The export added a channel voice packet outside the audition gestures."
                                if added else "The export omitted a channel voice packet outside the audition gestures.",
                                "actual" if added else "expected": [str(frame), header, value]})

    extra_packets(expected, exported, added=False)
    extra_packets(exported, expected, added=True)
    if expected != exported and Counter(expected) == Counter(exported):
        index, want, got = next((i, a, b) for i, (a, b) in enumerate(zip(expected, exported)) if a != b)
        diagnostics.append({"code": "UMP_PACKET_ORDER_CHANGED",
                            **packet_location(want[0], want[1], "sourcePackets", index),
                            "cause": "The export reordered the same timed MIDI 2.0 packets.",
                            "expected": [str(want[0]), *want[1:]], "actual": [str(got[0]), *got[1:]]})
    return diagnostics


def observe(data, expected, *, detailed=False):
    ppq, tempo, end, events, names = decode(data)
    voices = [event for event in events if (event[1] >> 20) & 15 in VOICE_STATUS]
    gestures = [event for event in voices if (event[1] >> 20) & 15 != 15]
    original = [event for event in expected if (event[1] >> 20) & 15 != 15]
    diagnostics = []
    pitch_losses = []
    for index, (want, got) in enumerate(zip_longest(original, gestures)):
        pointer = f"/gestures/{index}"
        if want is None or got is None:
            diagnostics.append({"code": "UMP_GESTURE_COUNT_CHANGED", "pointer": pointer,
                                "cause": "The export added or omitted a note or pressure event."})
            continue
        frame, header, value = want
        tick, actual_header, actual_value = got
        actual_frame = frames(tick, ppq, tempo)
        position = {"pointer": pointer, "targetId": f"note-index-{(header >> 8) & 127}", "frame": frame}
        if (actual_header, actual_value) != (header, value):
            diagnostics.append({"code": "UMP_GESTURE_WORDS_CHANGED", **position,
                                "cause": "The export changed the MIDI 2.0 packet words.",
                                "expected": [header, value], "actual": [actual_header, actual_value]})
        if (detailed and (header >> 20) & 15 == (actual_header >> 20) & 15 == 9
                and header & 255 == 3 and actual_header & 255 == 0):
            pitch_losses.append({"code": "UMP_NOTE_PITCH_ATTRIBUTE_OMITTED",
                                 **packet_location(frame, header, "gestures", index),
                                 "cause": "The exported Note On has no explicit Pitch 7.9 attribute.",
                                 "expected": [header, value], "actual": [actual_header, actual_value]})
        if actual_frame != frame:
            diagnostics.append({"code": "UMP_GESTURE_TIME_CHANGED", **position, "actualFrame": str(actual_frame),
                                "cause": "The export placed the event at a different time.",
                                "frameError": str(actual_frame - frame)})
    sequence = [(frames(tick, ppq, tempo), header, value) for tick, header, value in events]
    end_frame = frames(end, ppq, tempo)
    if end_frame != native.FRAMES:
        diagnostics.append({"code": "UMP_AUDITION_END_CHANGED", "pointer": "/endFrame", "expected": native.FRAMES,
                            "actual": str(end_frame), "cause": "The export changed the audition's end time."})
    return {"identity": native.playback.identify(data), "ppq": ppq, "tempo10nsPerQuarter": tempo,
            "endFrame": str(end_frame), "clipNamePackets": names,
            "performance": [[str(frame), header, value] for frame, header, value in sequence],
            "gestures": len(gestures), "diagnostics": diagnostics,
            **({"packetDiagnostics": pitch_losses + packet_losses(expected, sequence)} if detailed else {}),
            "exactTimedPerformance": sequence == expected,
            "exactAuditionEnd": end_frame == native.FRAMES}


def compare(source, before, reopened, *, detailed=False):
    expected = ump.read_clip(source)
    first, second = (observe(data, expected, detailed=detailed) for data in (before, reopened))
    replay_fields = ("ppq", "tempo10nsPerQuarter", "endFrame", "performance")
    stable = all(first[field] == second[field] for field in replay_fields)
    return {"scope": "file-export-only", "status": "stable" if stable else "changed",
            "source": native.playback.identify(source), "before": first, "reopened": second,
            "exportBytesEqual": before == reopened,
            "losslessAudition": all(result["exactTimedPerformance"] and result["exactAuditionEnd"]
                                     for result in (first, second))}


def pressure_can_retarget(events):
    active = Counter()
    for _, header, _ in events:
        status = (header >> 20) & 15
        # The Note Index is scoped by both UMP Group and channel.
        address = ((header >> 24) & 15, (header >> 16) & 15, (header >> 8) & 127)
        if status == 9:
            active[address] += 1
        elif status == 8 and active[address]:
            active[address] -= 1
        elif status == 10:
            group, channel, index = address
            peer = (group, channel, index ^ 1)
            return index in (0, 1) and active[address] == active[peer] == 1
    return False


def replay_capture(directory, retain=None, *, detailed=False, expected_packets=None):
    source_name, before_name, reopened_name, control_name = CAPTURE_CLIPS
    clips = {name: native.read_bounded(directory / name, 4096)
             for name in (source_name, before_name, reopened_name)}
    source, before, reopened = (clips[name] for name in (source_name, before_name, reopened_name))
    if expected_packets is not None:
        ump.verify_clip_packets(source, expected_packets)
    result = compare(source, before, reopened, detailed=detailed)
    if result["status"] != "stable":
        raise ValueError("The captured exports have different timed performance.")
    events = decode(reopened)[3]
    pressure = [(index, header, value) for index, (_, header, value) in enumerate(events)
                if (header >> 20) & 15 == 10]
    notes = {(header >> 8) & 127 for _, header, _ in events if (header >> 20) & 15 == 9}
    addressable = len(pressure) == 1 and notes == {0, 1} and pressure_can_retarget(events)
    control_path = directory / control_name
    if addressable:
        if not control_path.is_file():
            raise ValueError("Retained pressure addresses require the retargeted.midi2 negative control.")
        (_, header, value), = pressure
        packet = struct.pack(">II", header, value)
        alternate = struct.pack(">II", header ^ 0x100, value)
        index = (header >> 8) & 127
        control = native.read_bounded(control_path, 4096)
        if reopened.count(packet) != 1 or control != reopened.replace(packet, alternate):
            raise ValueError("The control must change only the reopened pressure Note Index.")
        refused = compare(source, before, control)
        if refused["status"] != "changed":
            raise ValueError("The changed pressure target was not detected.")
        clips[control_name] = control
        pressure_control = {"status": refused["status"], "clip": refused["reopened"]["identity"],
                            "originalIndex": index, "changedIndex": index ^ 1}
    else:
        if control_path.exists() or control_path.is_symlink():
            raise ValueError("The pressure control requires both audition notes and one scoped pressure packet.")
        pressure_control = {"status": "unavailable", "observedNoteKeys": sorted(notes),
                            "observedPressurePackets": len(pressure),
                            "code": "UMP_PRESSURE_CONTROL_UNAVAILABLE",
                            "targetId": "lead",
                            "pointer": "/reopened/performance",
                            "cause": "The export does not contain the expected pair of note addresses and one pressure targeting them."}
        if len(pressure) == 1:
            packet, header, _ = pressure[0]
            location = packet_location(result["reopened"]["performance"][packet][0], header,
                                       "reopened/performance", packet)
            pressure_control.update(location)

    native_folder = directory / "native"
    if native_folder.is_symlink() or not native_folder.is_dir():
        raise ValueError("Expected a native project folder.")
    members = sorted(native_folder.iterdir())
    if not 1 <= len(members) <= 16 or any(item.is_symlink() or not item.is_file() for item in members):
        raise ValueError("Expected one to sixteen regular native project files.")
    project = {item.name: native.read_bounded(item, 1_048_576) for item in members}
    if not all(project.values()):
        raise ValueError("Native project files must be nonempty.")
    result["nativeFiles"] = {name: native.playback.identify(data) for name, data in project.items()}
    result["pressureControl"] = pressure_control
    if retain is not None:
        retain.mkdir(parents=True)
        (retain / "native").mkdir()
        for folder, files in ((retain, clips), (retain / "native", project)):
            for name, data in files.items():
                (folder / name).write_bytes(data)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("source", "before", "reopened"):
        parser.add_argument(name, type=Path, nargs="?")
    parser.add_argument("--evidence", type=Path, help="Replay a saved project, export pair and pressure control")
    parser.add_argument("--retain", type=Path, help="Copy the verified evidence into a new directory")
    parser.add_argument("--require-lossless", action="store_true")
    parser.add_argument("--packet-losses", action="store_true", help="Report per-note management, pitch and added or omitted channel packets")
    args = parser.parse_args()
    clips = (args.source, args.before, args.reopened)
    if (args.evidence and any(clips)) or (not args.evidence and (not all(clips) or args.retain)):
        parser.error("Supply an evidence directory or all three clips. --retain requires --evidence.")
    try:
        report = (replay_capture(args.evidence, args.retain, detailed=args.packet_losses) if args.evidence
                  else compare(*(native.read_bounded(path, 4096) for path in clips), detailed=args.packet_losses))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Could not compare the audition exports: {error}\n")
    print(json.dumps(report, indent=2))
    return int(report["status"] != "stable" or (args.require_lossless and not report["losslessAudition"]))


if __name__ == "__main__":
    raise SystemExit(main())
