# SPDX-License-Identifier: MIT
"""Compare each playing block against two exact, independent source references."""

from argparse import ArgumentParser
from base64 import b64decode
from importlib import import_module
import json
from math import sin, tau
from pathlib import Path
from struct import pack
from wave import Error as WaveError

from ostf_sdk import SDK_VERSION, SdkError

seek = import_module("check-frozen-transit-seek")
native = import_module("check-frozen-transit-native-selection")
audio, routes = seek.audio, seek.routes
START, NOTE_START, END = 32768, 32775, 88000
SLICE, OFFSET, CLIPS = 1024, 1600, 75
SELECTOR = "clap:org.ostf.portable-dsp.source-selector-fixture"
VST3_SELECTOR = "vst3:49C009E315947843915904AA932DE192"


def inspect_project(path, state, activated, plan, expected_wav, selector_format="clap"):
    project = seek.json_file(path)
    lead, peer, _, instrument, master = project["tracks"]
    if (instrument["instrument"]["plugin"] != native.INSTRUMENT
            or b64decode(instrument["instrument"]["state"], validate=True) != state
            or instrument["instrument"]["params"]):
        raise ValueError("Instrument readback differs from the recorded decision.")
    selector = lead["mixer"]["inserts"][0]
    choice = 0 if activated else 1
    fixture_state = b"PDSS\x01\0\0\0" + pack("<f", choice)
    if selector_format == "vst3":
        # The host puts component and controller state in two length-prefixed sections.
        section = pack("<I", len(fixture_state)) + fixture_state
        fixture_state = b"SCV3" + section + section
    if (selector["plugin"] != (VST3_SELECTOR if selector_format == "vst3" else SELECTOR)
            or selector["key"] != {"from": {"Track": instrument["id"]}, "tap": "Post"}
            or selector["bypass"] or not selector["active"] or selector["params"].get("0", 1) != choice
            or b64decode(selector["state"], validate=True) != fixture_state):
        raise ValueError("The saved selector does not match the source and routing.")
    if (lead["mixer"]["mute"] or instrument["mixer"]["mute"] or not peer["mixer"]["mute"]
            or instrument["mixer"]["output"] != "None" or lead["mixer"]["output"] != "Main"
            or master["mixer"]["inserts"][0]["plugin"] != seek.TAP):
        raise ValueError("The capture routes contain an unexpected direct or muted source.")
    for track in (lead, instrument):
        if (track["mixer"]["volume_db"] != 0 or track["mixer"]["trim_db"] != 0
                or track["mixer"]["pan"] != [-1, 1] or any(track["mixer"]["sends"])):
            raise ValueError("The source track did not use the reviewed unity path.")
    playlist, = instrument["playlists"]
    clip, = playlist["clips"]
    sequence = clip["content"]["Midi"]["sequence"]
    note, = sequence["notes"]
    if (clip["start"] != NOTE_START or clip["muted"] or sequence["ctrls"]
            or [note[k] for k in ("pitch", "velocity", "channel", "start", "length")] != [69, 80, 0, 0, 4000]):
        raise ValueError("The sustained note differs from the reference.")
    playlist, = lead["playlists"]
    clips = playlist["clips"]
    media = clips[0]["content"]["Audio"]["source"]
    if len(clips) != CLIPS:
        raise ValueError("The repeated retained slices are incomplete.")
    for index, clip in enumerate(clips):
        if (clip["content"] != {"Audio": {"source": media, "offset": OFFSET}}
                or clip["start"] != START + SLICE * index or clip["length"] != SLICE or clip["muted"]):
            raise ValueError("A retained slice differs from the prepared placement.")
    source, = [row for row in project["sources"] if row["id"] == media]
    media_path = seek.source_path(source, plan["tracks"][0]["trackId"])
    data = routes.read(path.parent / media_path, 128_000)
    if routes.normalize_media(data, audio.FRAMES, media_path, audio.RATE) != audio.read_capture(expected_wav):
        raise ValueError("The WAV used for the retained slices differs from the approved source.")


def reference_native(frame):
    age = frame - NOTE_START
    if age < 0:
        return 0
    level = min(1, (age + 1) / audio.ATTACK) * 0.5 * 80 / 127 / 8
    return round(sin(age * tau * 440 / audio.RATE) * level * audio.SCALE)


def compare(folder, retained, selector_format="clap", restored=False):
    master, skipped, digest = seek.playing_capture(folder)
    if selector_format == "clap":
        selector, selector_skipped, _ = seek.playing_capture(folder, "source-select")
        if master != selector or skipped != selector_skipped:
            raise ValueError("The master is not the exact block output of the selector.")
    (left, right), = skipped
    last, tail = master[-1]
    if not left < right == 24576 or last + len(tail) // 2 < END:
        raise ValueError("The master trace does not cover the actual seek and active window.")
    starts = []
    maximum_error = 0
    native_playing = False
    for frame, block in master:
        if frame >= END:
            break
        count = min(len(block) // 2, END - frame)
        retained_error = native_error = 0
        retained_peak = native_peak = 0
        for at, value in enumerate(block[:count * 2]):
            position = frame + at // 2
            expected = 0 if position < START else retained[2 * ((position - START) % SLICE) + at % 2]
            candidate = reference_native(position)
            actual = round(value * audio.SCALE)
            retained_error = max(retained_error, abs(expected - actual))
            native_error = max(native_error, abs(candidate - actual))
            retained_peak = max(retained_peak, abs(expected))
            native_peak = max(native_peak, abs(candidate))
        if min(retained_error, native_error) > 1:
            raise ValueError(f"Callback at frame {frame} did not match either complete source.")
        if frame >= START and (native_error <= 1) == (retained_error <= 1):
            raise ValueError(f"Callback at frame {frame} did not distinguish the active sources.")
        if restored and native_error > 1:
            raise ValueError(f"Callback at frame {frame} did not play the restored native source.")
        if native_error <= 1 < retained_error:
            if not native_playing:
                if not min(retained_peak, native_peak):
                    raise ValueError("Both sources must be audible within the switching callback.")
                starts.append(frame)
            native_playing = True
        elif native_playing:
            raise ValueError("The mix returned to the retained source after switching.")
        maximum_error = max(maximum_error, min(native_error, retained_error))
    return {"nativeEntryFrames": starts, "seek": skipped[0], "playingCallbacks": len(master),
            "maxPcm24Difference": maximum_error, "masterPcmSha256": digest}


def verify(evidence, pin, capture, selector_format="clap"):
    _, plan, waves, _ = seek.approved_inputs(evidence, pin)
    approved = native.approved_fixture_state(evidence)
    samples = audio.samples(audio.read_capture(waves[0]))[OFFSET * 2:(OFFSET + SLICE) * 2]
    results = {}
    phases = ("switch", "retained", "reopened")
    if selector_format == "vst3":
        phases += ("restored",)
    for phase in phases:
        folder = capture / phase
        report = seek.json_file(folder / "selection.json")
        state = bytes.fromhex(report["stateHex"])
        active = state == approved
        restored = phase == "restored"
        requested = active and not restored
        if active != (phase != "retained") or report["response"] != ({"value": 0} if requested else None):
            raise ValueError("The source command does not match the read-back state.")
        for stage in ("readback", "saved"):
            inspect_project(capture / f"{phase}-{stage}.transit", state, restored or (stage == "saved" and active),
                            plan, waves[0], selector_format)
        result = compare(folder, samples, selector_format, restored)
        entries = result["nativeEntryFrames"]
        if (report["device"] != "No hardware (silent)" or report["locate"]["at"] != result["seek"][1]
                or not all(report[k]["playing"] for k in ("before", "located", "request", "after", "end"))
                or not report["before"]["position"] <= result["seek"][0]
                or len(entries) != int(active)
                or (requested and not report["request"]["position"] <= entries[0] <= report["after"]["position"])):
            raise ValueError("The observed switch does not match the host transport and command.")
        results[phase] = result
    result = {"sdkVersion": SDK_VERSION, "scope": "transit-active-source-selection-whole-callback",
              "suiteSha256": pin, "comparisonEndFrame": END, "runs": results}
    if selector_format == "vst3":
        result["selectorFormat"] = selector_format
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--selector-format", choices=("clap", "vst3"), default="clap")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.capture, args.selector_format), indent=2))
    except (EOFError, KeyError, OSError, SdkError, TypeError, ValueError, WaveError) as error:
        parser.exit(1, f"Could not replay the active Transit switch: {error}\n")


if __name__ == "__main__":
    main()
