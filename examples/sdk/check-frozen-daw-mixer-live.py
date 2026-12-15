# SPDX-License-Identifier: MIT
"""Replay the native REAPER mixer capture of reviewed frozen-track source gates."""

from argparse import ArgumentParser
from base64 import b64decode, b64encode
from fractions import Fraction
from importlib import import_module
from io import BytesIO
import json
from math import isclose, isfinite
from pathlib import Path, PureWindowsPath
import re
from struct import iter_unpack
import wave
from zipfile import BadZipFile, ZipFile

from ostf_sdk import SDK_VERSION, SdkError

from frozen_restore_boundary import BINDING_FORMAT, READY_FORMAT, RETAINED_FORMAT, select_frozen_source

live = import_module("check-frozen-routed-live")
audio, routes = live.audio, live.routes
PREFIX = 4096
SEEK_DESTINATION = PREFIX + 7 * audio.FRAMES // 4
PHASES = ("first", "reopen", "withheld")
DYNAMIC_PHASES = ("first", "reopen", "late", "withheld")
TICKET_PHASES = (*DYNAMIC_PHASES, "stale", "foreign")
SEEK_PHASES = ("seek-stale", "seek-current")
NAMES = ("lead-channel", "peer-channel", "submix", "Retained lead", "Restored lead")


def prepare_capture(evidence, suite_sha256, target):
    inputs, pcm, gains = live.prepare(evidence, suite_sha256)
    report = routes.verify(evidence, suite_sha256)
    plan = json.loads(routes.read(evidence / "refused/plan.json", routes.receiver.MAX_MAP))
    mixer = report["cases"]["refused"]["mixer"]
    channels, bus, master = live.mix.mixer_routes(plan)
    if (plan["mixer"] != mixer or bus["channelId"] != "submix" or master["gainDb"] != 0
            or [row["channelId"] for row in channels] != list(NAMES[:2])
            or [row["send"]["preFader"] for row in channels] != [False, True]
            or any(row["outputChannelId"] != master["channelId"] or not row["send"]["enabled"] for row in channels)):
        raise ValueError("The REAPER example requires the reviewed direct routes and pre/post-fader bus sends.")
    source = routes.read(evidence / "source.ostfp", routes.receiver.LIMITS.max_archive_bytes)
    if routes.digest(source) != report["archiveSha256"]:
        raise ValueError("The approved OSTFP changed during preparation.")
    with ZipFile(BytesIO(source)) as archive:
        score = json.loads(archive.read("score.ostf"))
    lead, = (track for track in score["tracks"] if track["id"] == plan["tracks"][0]["trackId"])
    clip, = lead["clips"]
    note, = clip["notes"]
    tempo, = score["timeline"]["tempoChanges"]
    if clip["start"] != 0 or tempo["at"] != 0 or tempo["bpm"] != 120:
        raise ValueError("The live example requires a single lead clip and the approved fixed tempo.")
    tick = Fraction(audio.RATE * 60, tempo["bpm"] * score["ppq"])
    start, end = note["start"] * tick, (note["start"] + note["duration"]) * tick
    if start.denominator != 1 or end.denominator != 1 or not 0 <= start < end <= audio.FRAMES:
        raise ValueError("The approved lead note falls outside the playback window or between frames.")
    settings = [*(10 ** (row["gainDb"] / 20) for row in (*channels, bus)),
                *(10 ** (row["send"]["gainDb"] / 20) for row in channels),
                note["pitch"], note["velocity"], int(start), int(end)]
    waves = {}
    for index, (name, expected) in enumerate(zip(("lead", "peer"), pcm, strict=True), 1):
        wav = routes.read(evidence / f"refused/media-{index}.wav", audio.MAX_WAV_BYTES)
        if audio.read_capture(wav) != expected:
            raise ValueError(f"The materialized WAV differs from the approved source: {name}.")
        waves[f"{name}.wav"] = wav
    target.mkdir()
    for name, wav in waves.items():
        (target / name).write_bytes(wav)
    (target / "native-state.b64").write_bytes(b64encode(inputs["approved.bin"][:12]))
    (target / "recipe.txt").write_text(" ".join(map(str, settings)), encoding="ascii")
    return {"sourceSuiteSha256": suite_sha256, "expectedLinearGains": gains,
            "noteFrames": [int(start), int(end)], "segmentFrames": audio.FRAMES}


def verify_project(project, expected_state, phase, mixer, *, dynamic=False):
    master, *tracks = re.split(r"^  <TRACK ", project.decode("utf-8").replace("\r\n", "\n"), flags=re.M)
    gain = re.findall(r"^  MASTER_VOLUME (\S+) 0 ", master, re.M)
    if (gain != ["1"] or master.count("    BYPASS 0 0 0\n") != 1
            or '    <JS ostf_frozen_restore_master_capture ""\n' not in master):
        raise ValueError("Unexpected master gain or capture effect.")
    names = NAMES if mixer is not None else (*NAMES[:2], *NAMES[3:])
    rows = {row["channelId"]: row for row in mixer["channels"]} if mixer is not None else {}
    expected_receives = {"lead-channel": [(names.index("Retained lead"), 0, 1.0, 0),
                                          (names.index("Restored lead"), 0, 1.0, 2 if dynamic else 0)]}
    if mixer is not None:
        expected_receives["submix"] = [
            (0, 0, 10 ** (rows["lead-channel"]["send"]["gainDb"] / 20), 0),
            (1, 3, 10 ** (rows["peer-channel"]["send"]["gainDb"] / 20), 0),
        ]
    for name, text in zip(names, tracks, strict=True):
        names = re.findall(r'^    NAME (?:"([^"]+)"|(\S+))$', text, re.M)
        direct = 0 if name in NAMES[3:] else 1
        gate = dynamic and name == "lead-channel"
        gain, = re.findall(r"^    VOLPAN (\S+) 0 1 -1 1$", text, re.M)
        if (names != [(name, "") if " " in name else ("", name)]
                or text.count(f"    MAINSEND {direct} 0\n") != 1 or "    MUTESOLO 0 0 0\n" not in text
                or f"    NCHAN {4 if gate else 2}\n" not in text
                or not isclose(float(gain), 10 ** (rows.get(name, {}).get("gainDb", 0) / 20))
                or re.search(r"^    (HWOUT|<\w*ENV)\b", text, re.M)):
            raise ValueError(f"The saved mixer channel changed: {name}.")
        receives = re.findall(r"^    AUXRECV (.+)$", text, re.M)
        expected = expected_receives.get(name, [])
        if len(receives) != len(expected):
            raise ValueError(f"The saved receives changed: {name}.")
        for line, (source, mode, level, destination) in zip(receives, expected, strict=True):
            fields = line.split()
            if (fields[:2] != [str(source), str(mode)] or not isclose(float(fields[2]), level)
                    or fields[3:] != ["0", "0", "0", "0", "0", str(destination), "-1:U", "31", "-1", "''"]):
                raise ValueError(f"The saved receive tap or gain changed: {name}.")
        starts = [round(float(value) * audio.RATE) for value in re.findall(r"^      POSITION (\S+)$", text, re.M)]
        lengths = [round(float(value) * audio.RATE) for value in re.findall(r"^      LENGTH (\S+)$", text, re.M)]
        if name == "peer-channel":
            positions, media = [PREFIX + step * audio.FRAMES for step in range(3)], ["peer.wav"] * 3
        elif name == "Retained lead":
            positions = [PREFIX + step * audio.FRAMES for step in range(3 if dynamic else 1)]
            media = ["lead.wav"] * len(positions)
        else:
            positions = [PREFIX + 2 * audio.FRAMES] if name == "Restored lead" and (dynamic or phase != "withheld") else []
            media = []
        paths = re.findall(r'^        FILE "([^"]+)"$', text, re.M)
        if (starts != positions or lengths != [audio.FRAMES] * len(positions)
                or text.count("    <ITEM\n") != len(positions)
                or [PureWindowsPath(path).name for path in paths] != media):
            raise ValueError(f"The saved source schedule changed: {name}.")
        if name == "Restored lead":
            state, = re.findall(r"^        <STATE\n([ A-Za-z0-9+/=\n]+)^        >", text, re.M)
            if (' org.ostf.portable-dsp.sine-poly-preview ""\n' not in text
                    or text.count("      BYPASS 0 0 0\n") != 1
                    or b64decode("".join(state.split()), validate=True) != expected_state
                    or text.count("      <SOURCE MIDI\n") != len(positions)):
                raise ValueError("The saved native instrument or its approved state changed.")
        elif gate:
            if (text.count("      BYPASS 0 0 0\n") != 1 or '      <JS ostf_frozen_restore_gate ""\n' not in text
                    or text.count("      <JS_PINMAP\n") != 1):
                raise ValueError("The lead channel is missing its four-input restore gate.")
        elif "    <FXCHAIN" in text:
            raise ValueError(f"The saved track has an unexpected effect: {name}.")


def integer_fields(path):
    fields = routes.read(path, 1024).decode("ascii").split("\t")
    times = [float(value) for value in fields]
    if not all(value.is_integer() for value in times):
        raise ValueError("The source gate contains a non-integer frame observation.")
    return tuple(map(int, times))


def verify_transition(capture, phase, approved, before, binding=None):
    attempted, ready, admitted, boundary, selected, count, *tickets = integer_fields(capture / f"{phase}-switch.tsv")
    switch = 2 * audio.FRAMES
    if (len(before) != len(approved) or before == approved or boundary != PREFIX + switch or count != 1
            or selected != int(phase in ("first", "reopen"))):
        raise ValueError(f"{phase}: did not latch the expected source at the saved boundary.")
    if phase == "withheld":
        if attempted or ready or admitted:
            raise ValueError("The withheld control attempted to restore a state.")
    else:
        after = b64decode(routes.read(capture / f"{phase}-after.b64", 256), validate=True)
        if attempted != 1 or admitted != 1 or after != approved:
            raise ValueError(f"{phase}: the host did not publish the exact approved restore readback.")
        if (phase == "late" and not switch < ready < 3 * audio.FRAMES
                or phase != "late" and not 0 < ready < switch):
            raise ValueError(f"{phase}: the restore was observed on the wrong side of the boundary.")
    observation = {"restoreAttempted": bool(attempted), "approvedReadback": bool(admitted),
                   "restoreObservedFrameInCapture": ready if attempted else None,
                   "switchProjectFrame": boundary, "selectedSource": "native" if selected else "retained",
                   "boundaryCount": count}
    if binding is None:
        if tickets:
            raise ValueError("Replay the stamped capture with --tickets.")
        return observation
    expected, published = tickets
    if expected != 2 or published != {"stale": 1, "foreign": 3, "withheld": 0}.get(phase, 2):
        raise ValueError(f"{phase}: transport tickets differ from this capture case.")
    retained = {"format": RETAINED_FORMAT, "binding": binding, "verifiedWaveSha256": binding["waveSha256"]}
    prepared = None
    if admitted:
        offered = dict(binding)
        if published == 1:
            offered["generation"] -= 1
        elif published == 3:
            offered["routeId"] = "fixture/foreign-activation"
        prepared = {"format": READY_FORMAT, "binding": offered, "readbackSha256": routes.digest(after),
                    "readyFrame": PREFIX + ready}
    decision = select_frozen_source(binding, retained, prepared)
    if decision["selectedSource"] != observation["selectedSource"]:
        raise ValueError(f"{phase}: the host source differs from the reference boundary decision.")
    return {**observation, "armedTicket": expected, "publishedTicket": published,
            "binding": binding, "retainedReceipt": retained, "preparedReceipt": prepared, "decision": decision}


def verify_seek_transition(capture, phase, approved, before, binding):
    old_end, destination, gate_seeks, master_end, master_destination, master_seeks, generation, refreshed = (
        integer_fields(capture / f"{phase}-seek.tsv")
    )
    attempted, ready, admitted, boundary, selected, evaluations, initial_ticket, published = (
        integer_fields(capture / f"{phase}-switch.tsv")
    )
    current = phase == "seek-current"
    after = b64decode(routes.read(capture / f"{phase}-after.b64", 256), validate=True)
    if (gate_seeks != 1 or master_seeks != 1 or generation != 3 or initial_ticket != 2
            or (old_end, destination) != (master_end, master_destination)
            or destination != SEEK_DESTINATION or not PREFIX + ready < old_end < destination
            or attempted != 1 or admitted != 1 or evaluations != 1 or after != approved or before == approved
            or boundary != binding["boundaryFrame"] or published != (generation if current else initial_ticket)
            or (current and not destination <= refreshed < boundary) or (not current and refreshed)):
        raise ValueError(f"{phase}: expected one observed seek with a matching generation and publication history.")
    retained = {"format": RETAINED_FORMAT, "binding": binding, "verifiedWaveSha256": binding["waveSha256"]}
    previous = {"format": READY_FORMAT, "binding": {**binding, "generation": initial_ticket},
                "readbackSha256": routes.digest(after), "readyFrame": PREFIX + ready}
    prepared = ({**previous, "binding": binding, "readyFrame": refreshed} if current else previous)
    decision = select_frozen_source(binding, retained, prepared)
    if selected != int(current) or decision["selectedSource"] != ("native" if selected else "retained"):
        raise ValueError(f"{phase}: the observed seek boundary selected a different source.")
    return {"skippedProjectFrames": [old_end, destination], "newGeneration": generation,
            "binding": binding, "previousReceipt": previous, "preparedReceipt": prepared,
            "retainedReceipt": retained, "decision": decision}


def verify(evidence, suite_sha256, capture, *, dynamic=False, tickets=False, seek=False):
    inputs, pcm, gains = live.prepare(evidence, suite_sha256)
    offline = routes.verify(evidence, suite_sha256)
    mixer = offline["cases"]["refused"]["mixer"]
    if tickets or seek:
        suite_bytes = routes.read(evidence / "suite.json", routes.receiver.MAX_MAP)
        review_bytes = routes.read(evidence / "review.json", routes.receiver.MAX_MAP)
        suite = json.loads(suite_bytes)
        if routes.digest(suite_bytes) != suite_sha256 or routes.digest(review_bytes) != suite["reviewSha256"]:
            raise ValueError("Reviewed boundary inputs changed while preparing replay.")
        approved_track, = (row for row in json.loads(review_bytes)["tracks"] if row["channelId"] == suite["channelId"])
        binding = {"format": BINDING_FORMAT, "archiveSha256": offline["archiveSha256"],
                   "reviewSha256": suite["reviewSha256"], "channelId": approved_track["channelId"],
                   "rendererKind": approved_track["renderer"]["kind"], "rendererId": approved_track["renderer"]["id"],
                   "stateSha256": approved_track["stateSha256"], "waveSha256": approved_track["waveSha256"],
                   "generation": 3 if seek else 2, "sampleRateHz": audio.RATE, "boundaryFrame": PREFIX + 2 * audio.FRAMES}
        dynamic = True
    return verify_captures(capture, inputs["approved.bin"][:12], pcm, gains, mixer, suite_sha256,
                           dynamic=dynamic, tickets=tickets, seek=seek, binding=binding if tickets or seek else None)


def verify_captures(capture, approved, pcm, gains, mixer, suite_sha256, *,
                    dynamic=False, tickets=False, seek=False, binding=None):
    lead, peer = map(audio.samples, pcm)
    both = [round(x * gains[0] + y * gains[1]) for x, y in zip(lead, peer, strict=True)]
    peer_only = [round(value * gains[1]) for value in peer]
    for name, expected in zip(("lead.wav", "peer.wav"), pcm, strict=True):
        if audio.read_capture(routes.read(capture / name, audio.MAX_WAV_BYTES)) != expected:
            raise ValueError(f"The materialized WAV differs from the approved source: {name}.")
    reports, rendered = {}, {}
    frames = 3 * audio.FRAMES
    phases = SEEK_PHASES if seek else TICKET_PHASES if tickets else DYNAMIC_PHASES if dynamic else PHASES
    for phase in phases:
        version, mode, rate, block, count, discontinuities = routes.read(
            capture / f"{phase}-capture.tsv", 1024).decode("ascii").split("\t")
        project = routes.read(capture / f"{phase}.rpp", 131_072)
        before = b64decode(routes.read(capture / f"{phase}-before.b64", 256), validate=True) if dynamic else approved
        verify_project(project, before, phase, mixer, dynamic=dynamic)
        gap = 0
        if seek:
            current = {**binding, "routeId": f"fixture/{phase}/{routes.digest(project)}"}
            seek_result = verify_seek_transition(capture, phase, approved, before, current)
            first, last = seek_result["skippedProjectFrames"]
            gap = last - first
        if mode != "WASAPI" or int(rate) != audio.RATE or float(count) != frames - gap or float(discontinuities) != 0:
            raise ValueError(f"{phase}: the master tap did not capture the expected project frames.")
        data = routes.read(capture / f"{phase}.f32le", frames * 8)
        samples = [value for value, in iter_unpack("<f", data)]
        if len(samples) != frames * 2 or not all(isfinite(value) for value in samples):
            raise ValueError(f"{phase}: invalid master audio.")
        size = 2 * audio.FRAMES
        expected_cycles = (both, both, both) if dynamic else (both, peer_only, peer_only if phase == "withheld" else both)
        if seek:
            timeline = both * 3
            timeline[2 * (first - PREFIX):2 * (last - PREFIX)] = [0] * (2 * gap)
            expected_cycles = tuple(timeline[index:index + size] for index in range(0, len(timeline), size))
        errors = [
            max(abs(round(actual * audio.SCALE) - expected)
                for actual, expected in zip(samples[index * size:(index + 1) * size], reference, strict=True))
            for index, reference in enumerate(expected_cycles)
        ]
        if max(errors) > 1:
            raise ValueError(f"{phase}: master mix differs from the reviewed sources: {errors}.")
        rendered[phase] = data
        reports[phase] = {"hostVersion": version, "audioDriver": mode, "sampleRateHz": int(rate),
                          "reportedBlockFrames": int(block), "capturedFrames": frames - gap, "frameDiscontinuities": 0,
                          "captureSha256": routes.digest(data), "projectSha256": routes.digest(project),
                          "maxPcm24ErrorByCycle": errors}
        if seek:
            completed = routes.read(capture / f"{phase}-completed.rpp", 131_072)
            verify_project(completed, approved, phase, mixer, dynamic=True)
            reports[phase].update(seek=seek_result, completedProjectSha256=routes.digest(completed))
        elif dynamic:
            current = {**binding, "routeId": f"fixture/{phase}/{routes.digest(project)}"} if tickets else None
            transition = verify_transition(capture, phase, approved, before, current)
            completed = routes.read(capture / f"{phase}-completed.rpp", 131_072)
            verify_project(completed, approved if transition["approvedReadback"] else before, phase, mixer, dynamic=True)
            reports[phase].update(transition=transition, completedProjectSha256=routes.digest(completed))
    if not seek and rendered["first"] != rendered["reopen"]:
        raise ValueError("The master PCM changed after the DAW reopened the saved session.")
    if dynamic and not seek and rendered["late"] != rendered["withheld"]:
        raise ValueError("The late state altered the retained mix before the next authorized transition.")
    if tickets and any(rendered[phase] != rendered["withheld"] for phase in ("stale", "foreign")):
        raise ValueError("A different transport ticket altered the retained mix.")
    scope = "daw-owned-live-restore-at-boundary" if dynamic else "scheduled-daw-owned-static-mixer-live-master"
    if seek:
        scope = "daw-owned-frozen-source-generation-after-forward-seek"
    return {"scope": scope, "sdkVersion": SDK_VERSION,
            "sourceSuiteSha256": suite_sha256, "expectedLinearGains": gains, "phases": reports}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true", help="Write reviewed setup files to a new capture folder")
    mode.add_argument("--dynamic", action="store_true", help="Verify live state restoration and the late control")
    mode.add_argument("--tickets", action="store_true", help="Verify generation and activation ticket controls")
    mode.add_argument("--seek", action="store_true", help="Verify a real forward seek and revalidated restoration")
    args = parser.parse_args()
    try:
        options = (args.evidence, args.suite_sha256, args.capture)
        report = prepare_capture(*options) if args.prepare else verify(*options, dynamic=args.dynamic,
                                                                       tickets=args.tickets, seek=args.seek)
        print(json.dumps(report, indent=2))
    except (BadZipFile, EOFError, KeyError, OSError, SdkError, TypeError, ValueError, wave.Error) as error:
        parser.exit(1, f"Could not replay the DAW master capture: {error}\n")


if __name__ == "__main__":
    main()
