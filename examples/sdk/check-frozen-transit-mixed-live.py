# SPDX-License-Identifier: MIT
"""Check Transit playback of the reviewed mixed-preset OSTFP on two audible routes."""

from argparse import ArgumentParser
from base64 import b64decode
from fractions import Fraction
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack, pack

from ostf_sdk import SDK_VERSION, SdkError

from frozen_restore_boundary import READY_FORMAT, RETAINED_FORMAT, TIMING_FORMAT, select_frozen_source

mixed = import_module("check-frozen-mixed-live")
active = import_module("check-frozen-transit-active-switch")
seek, audio = active.seek, mixed.audio
STARTS = (4096, 24576)
END = 36864
NATIVE_LEAD_OFFSET = -1
CONTROLS = {
    "fresh": None,
    "reopen": None,
    "late": "restore-ready-too-late",
    "withheld": "source-unavailable",
    "stale": "wrong-transport-generation",
    "foreign": "wrong-transport-route",
}


def inspect(data, state, choice):
    project = json.loads(data)
    lead, peer, _, instrument, master = project["tracks"]
    if [lead["name"], peer["name"], instrument["name"]] != ["lead", "peer", "Candidate"]:
        raise ValueError("Unexpected Transit track identity.")
    for track, output in ((lead, "Main"), (peer, "Main"), (instrument, "None")):
        mix = track["mixer"]
        if (mix["output"] != output or mix["mute"] or mix["volume_db"] or mix["trim_db"]
                or mix["pan"] != [-1, 1] or any(mix["sends"])):
            raise ValueError("The two reviewed sources must play independently at unity.")
    effect = lead["mixer"]["inserts"][0]
    if (effect["plugin"] != active.SELECTOR or not effect["active"] or effect["bypass"]
            or effect["key"] != {"from": {"Track": instrument["id"]}, "tap": "Post"}
            or b64decode(effect["state"], validate=True) != b"PDSS\x01\0\0\0" + pack("<f", choice)
            or effect["params"].get("0", 1) != choice
            or master["mixer"]["inserts"][0]["plugin"] != seek.TAP):
        raise ValueError("The saved source selector or master probe differs from the observed route.")
    source = instrument["instrument"]
    if (source["plugin"] != active.native.INSTRUMENT or source["params"]
            or b64decode(source["state"], validate=True) != state):
        raise ValueError("Transit did not preserve the approved native state.")
    clip, = instrument["playlists"][0]["clips"]
    sequence = clip["content"]["Midi"]["sequence"]
    note, = sequence["notes"]
    if (clip["start"] != STARTS[1] or clip["muted"] or sequence["ctrls"]
            or [note[k] for k in ("pitch", "velocity", "channel", "start", "length")] != [69, 80, 0, 40, 123]):
        raise ValueError("The prepared native note differs from the reviewed note.")
    sources = {source["path"]: source["id"] for source in project["sources"]}
    for track in (lead, peer):
        clips = track["playlists"][0]["clips"]
        if len(clips) != len(STARTS):
            raise ValueError("The retained clips are incomplete.")
        for clip, start in zip(clips, STARTS, strict=True):
            if (clip["start"] != start or clip["length"] != audio.FRAMES or clip["muted"]
                    or clip["content"] != {"Audio": {"source": sources[f"Audio Files/{track['name']}.wav"],
                                                    "offset": 0}}):
                raise ValueError("The retained clip placement or media reference differs.")


def compare(folder, stems, selected_native):
    master, skipped, digest = seek.playing_capture(folder)
    selector, selector_skipped, selector_digest = seek.playing_capture(folder, "source-select")
    if skipped or selector_skipped or [(f, len(p)) for f, p in master] != [(f, len(p)) for f, p in selector]:
        raise ValueError("Transit did not report continuous, aligned master and selector callbacks.")
    lead, peer = stems
    error_lead = error_mix = unaligned_error = peer_frames = checked = 0
    for (frame, mixed_block), (_, lead_block) in zip(master, selector, strict=True):
        for index, (mix, selected) in enumerate(zip(mixed_block, lead_block, strict=True)):
            at = frame + index // 2
            if at >= END:
                break
            if index % 2 == 0:
                checked += 1
            start = next((start for start in STARTS if start <= at < start + audio.FRAMES), None)
            native_window = selected_native and start == STARTS[1]
            left = right = 0
            if start is not None:
                offset = 2 * (at - start) + index % 2
                left, right = lead[offset], peer[offset]
                if native_window:
                    unaligned_error = max(unaligned_error, abs(round(selected * audio.SCALE) - left))
                    native_offset = offset - 2 * NATIVE_LEAD_OFFSET
                    left = lead[native_offset] if native_offset < len(lead) else 0
            peer_frames += bool(right) and index % 2 == 0
            lead_error = abs(round(selected * audio.SCALE) - left)
            mix_error = abs(round(mix * audio.SCALE) - left - right)
            if max(lead_error, mix_error) > int(native_window):
                raise ValueError(f"Playback differs at frame {at} (lead {lead_error}, mix {mix_error}).")
            if abs(round((mix - selected) * audio.SCALE) - right) > int(native_window):
                raise ValueError(f"The independent peer route differs at frame {at}.")
            error_lead, error_mix = max(error_lead, lead_error), max(error_mix, mix_error)
    if checked != END or not peer_frames or (selected_native and unaligned_error <= 1):
        raise ValueError("The callback traces do not cover the full range with an audible peer.")
    return {"frames": checked, "callbackFrameSizes": sorted({len(block) // 2 for _, block in master}),
            "nonzeroPeerFrames": peer_frames,
            "maxLeadPcm24Difference": error_lead, "maxMasterPcm24Difference": error_mix,
            "nativeLeadOffsetFrames": NATIVE_LEAD_OFFSET if selected_native else None,
            "maxUnalignedLeadPcm24Difference": unaligned_error, "masterPcmSha256": digest, "selectorPcmSha256": selector_digest}


def read_note_gates(folder, sample_rate):
    traces = [(file, seek.json_file(file)) for file in sorted(folder.glob("notes-*.json"))]
    (trace_file, trace), = [(file, row) for file, row in traces if row["events"]]
    gates = [row for row in trace["events"]
             if row["type"] == 10 and (row["midi"][0] & 0xF0) in (0x90, 0x80)]
    if (trace["omitted"] or trace["sampleRate"] != sample_rate
            or [row["midi"] for row in gates] != [[0x90, 69, 80], [0x80, 69, 0]]):
        raise ValueError("The instrument must observe the two reviewed MIDI gates.")
    origin, = [row for row in trace["events"]
               if row["type"] == 10 and row["midi"] == [0xB0, 121, 0]
               and row["transportSecondsQ31"] == row["offset"] == row["transportOffset"] == 0
               and (row["transportFlags"] & 0x12) == 0x12]
    activation_origin = origin["frame"]
    timing = trace["callbackTiming"]
    if timing["omitted"]:
        raise ValueError("The instrument callback timing is incomplete.")
    blocks = {}
    block_start = 0
    for size, _, status in timing["blocks"]:
        if size <= 0 or status != 1:
            raise ValueError("The instrument did not complete a callback.")
        blocks[block_start] = size
        block_start += size
    frames = []
    for row in gates:
        block_size = blocks.get(row["frame"] - row["offset"], 0)
        if (row["transportFlags"] & 0x12) != 0x12 or not 0 <= row["offset"] < block_size:
            raise ValueError("A note gate lacks a playing timestamp or has an invalid event offset.")
        seconds = Fraction(row["transportSecondsQ31"] * sample_rate, seek.CLAP_SECTIME_FACTOR)
        at = round(seconds) + row["offset"] - row["transportOffset"]
        if (row["frame"] - activation_origin != at
                or row["steadyTime"] - origin["steadyTime"] + row["offset"] != at):
            raise ValueError("The instrument and host callback clocks differ at the note gate.")
        frames.append(at)
    return trace_file, trace, activation_origin, block_start, frames


def note_timing(folder, stems, active_native, score_frames):
    trace_file, trace, activation_origin, block_end, frames = read_note_gates(folder, audio.RATE)
    differences = [actual - STARTS[1] - relative for actual, relative in zip(frames, score_frames, strict=True)]
    if differences != [NATIVE_LEAD_OFFSET, NATIVE_LEAD_OFFSET]:
        raise ValueError(f"The observed gate timing differs from the known lead offset: {differences}.")

    pcm = trace["callbackPcm"]
    file = pcm["file"]
    if (file != trace_file.with_suffix(".f32").name or pcm["channels"] != 2 or not pcm["written"]
            or pcm["encoding"] != "float32-interleaved" or pcm["byteOrder"] != "little"
            or pcm["frames"] != pcm["activationFrames"] or pcm["frames"] < activation_origin + END):
        raise ValueError("The instrument callback PCM is incomplete.")
    data = seek.routes.read(folder / file, seek.CALLBACK_PCM_LIMIT)
    if len(data) != pcm["frames"] * 8 or block_end != pcm["frames"]:
        raise ValueError("The instrument callback PCM extent differs from its trace.")
    data = data[activation_origin * 8:(activation_origin + END) * 8]
    selector, _, _ = seek.playing_capture(folder, "source-select")
    lead_pcm = [(frame, block) for frame, block in selector if STARTS[1] <= frame < END]
    for frame, block in lead_pcm:
        tapped = pack(f"<{len(block)}f", *block)
        if active_native and tapped != data[frame * 8:frame * 8 + len(tapped)]:
            raise ValueError("The selected lead differs from the instrument callback output.")
    if not lead_pcm or not all(isfinite(value) for value, in iter_unpack("<f", data[:END * 8])):
        raise ValueError("The instrument comparison window lacks finite samples.")
    retained = stems[0]
    if any(abs(round(value * audio.SCALE) - retained_at) > 1
           for (value,), retained_at in zip(iter_unpack("<f", data[(STARTS[1] - 1) * 8:
                                                                 (STARTS[1] + audio.FRAMES - 1) * 8]), retained,
                                            strict=True)):
        raise ValueError("The instrument PCM does not match the reviewed lead at the observed gate offset.")
    return {"reviewedFrames": [STARTS[1] + frame for frame in score_frames],
            "transportEventFrames": frames, "offsetFrames": differences,
            "instrumentPlaybackSha256": mixed.digest(data[:END * 8])}


def compare_resampled_callbacks(folder, sample_rate):
    master, skipped, _ = seek.playing_capture(folder, sample_rate=sample_rate)
    selector, selector_skipped, _ = seek.playing_capture(folder, "source-select", sample_rate=sample_rate)
    if skipped or selector_skipped or [(f, len(p)) for f, p in master] != [(f, len(p)) for f, p in selector]:
        raise ValueError("The resampled master and selector callback clocks differ.")
    master_pcm = b"".join(pack(f"<{len(block)}f", *block) for _, block in master)[:END * 8]
    selector_pcm = b"".join(pack(f"<{len(block)}f", *block) for _, block in selector)[:END * 8]
    if (len(master_pcm) != END * 8 or len(selector_pcm) != END * 8
            or not any(value for value, in iter_unpack("<f", selector_pcm))
            or master_pcm == selector_pcm):
        raise ValueError("The resampled callbacks do not contain both audible routes.")
    return {"frames": END, "callbackFrameSizes": sorted({len(block) // 2 for _, block in master}),
            "masterPcmSha256": mixed.digest(master_pcm), "selectorPcmSha256": mixed.digest(selector_pcm)}


def timing_from_rehearsal(binding, current_project, rehearsed_project, frames, ready_frame):
    """Qualify a current route from a measured rehearsal of the same saved settings."""
    current = json.loads(current_project)
    rehearsed = json.loads(rehearsed_project)
    for settings in (current, rehearsed):
        settings.pop("name")
    if current != rehearsed or current["sample_rate"] != binding["sampleRateHz"]:
        raise ValueError("The current Transit route differs from the timing rehearsal.")
    return {"format": TIMING_FORMAT, "binding": binding, "observedFrames": frames, "readyFrame": ready_frame}


def verify(evidence, pin, capture, *, note_origin=False, strict_timing=False,
           device_label="No hardware (silent)", resampled_rate=None):
    payloads, state, expected, reasons = mixed.inputs(evidence, pin)
    waves = [payloads[name] for name in ("lead.wav", "peer.wav")]
    for name, approved in zip(("lead.wav", "peer.wav"), waves, strict=True):
        if seek.routes.read(capture / "Audio Files" / name, len(approved)) != approved:
            raise ValueError(f"Transit media {name} differs from the reviewed bytes.")
    stems = [audio.samples(audio.read_capture(wave)) for wave in waves]
    runs = {}
    score_frames = [int(value) for value in payloads["recipe.txt"].split()[-2:]]
    if resampled_rate is not None:
        expected["sampleRateHz"] = resampled_rate
        controls = dict.fromkeys(("fresh", "reopen"), "source-timing-unavailable")
    elif strict_timing:
        controls = {"fresh": "source-timing-unavailable"}
    elif note_origin:
        controls = {phase: CONTROLS[phase] for phase in ("fresh", "reopen", "late")}
    else:
        controls = CONTROLS
    project_configuration = None
    for phase, code in controls.items():
        folder = capture / phase
        written = seek.routes.read(capture / f"{phase}-readback.transit", seek.PROJECT_LIMIT)
        saved = seek.routes.read(capture / f"{phase}-saved.transit", seek.PROJECT_LIMIT)
        report = seek.json_file(folder / "selection.json")
        selected_native = code is None
        binding = {**expected, "routeId": f"transit/{phase}/{mixed.digest(written)}"}
        retained = {"format": RETAINED_FORMAT, "binding": binding, "verifiedWaveSha256": mixed.digest(waves[0])}
        request, after = (report[key]["position"] for key in ("request", "after"))
        if (report["device"] != device_label or report["binding"] != binding
                or report["retained"] != retained or not (10240 if note_origin or strict_timing or resampled_rate is not None else 14336) <= request <= after < STARTS[1]
                or report["end"]["position"] < END
                or not all(report[key]["playing"] for key in ("before", "request", "after", "end"))):
            raise ValueError(f"{phase}: incomplete or mismatched transport evidence.")
        offered = dict(binding)
        if phase == "stale":
            offered["generation"] -= 1
        if phase == "foreign":
            offered["routeId"] += ".other"
        prepared = None if phase == "withheld" else {
            "format": READY_FORMAT, "binding": offered, "readbackSha256": mixed.digest(state),
            "readyFrame": STARTS[1] if phase == "late" else request,
        }
        rate = audio.RATE if resampled_rate is None else resampled_rate
        score_clock = [STARTS[1] + round(Fraction(frame * rate, audio.RATE)) for frame in score_frames]
        expected_frames = score_clock if strict_timing or resampled_rate is not None else None
        decision = select_frozen_source(binding, retained, prepared, expected_frames=expected_frames)
        if (report["ready"] != prepared or report["decision"] != decision
                or [item["code"] for item in decision["diagnostics"]] != ([] if selected_native else [code])
                or decision["selectedSource"] != ("native" if selected_native else "retained")
                or report["response"] != ({"value": 0} if selected_native else None)):
            raise ValueError(f"{phase}: the routing command differs from the verified readiness.")
        inspect(written, state, 1)
        inspect(saved, state, int(not selected_native))
        if resampled_rate is None:
            observed = compare(folder, stems, selected_native)
        else:
            settings = [json.loads(data) for data in (written, saved)]
            if any(project["sample_rate"] != rate or project["tempo"]["tempos"] != [{"tick": 0, "bpm": 120.0}]
                   for project in settings):
                raise ValueError("The saved Transit project does not match the verified processing clock.")
            for project in settings:
                project.pop("name")  # Transit names each save after its destination.
            if settings[0] != settings[1] or (project_configuration is not None and settings[0] != project_configuration):
                raise ValueError("The retained settings changed across save or reopen.")
            project_configuration = settings[0]
            *_, actual_frames = read_note_gates(folder, rate)
            if actual_frames != score_clock:
                raise ValueError(f"At {rate} Hz, the observed gates {actual_frames} differ from {score_clock}.")
            observed = {**compare_resampled_callbacks(folder, rate),
                        "reviewedFrames": score_clock, "transportEventFrames": actual_frames}
        runs[phase] = {**observed, "decision": decision, "commandWindow": [request, after]}
    if note_origin or strict_timing:
        for phase, code in controls.items():
            runs[phase]["noteTiming"] = note_timing(capture / phase, stems, code is None, score_frames)
        if len({value["noteTiming"]["instrumentPlaybackSha256"] for value in runs.values()}) != 1:
            raise ValueError("The readiness control changed the instrument output itself.")
    scope = "transit-mixed-retained-and-native-callbacks"
    if note_origin:
        scope = "transit-mixed-note-event-origin"
    if strict_timing:
        scope = "transit-mixed-source-timing-required"
    if resampled_rate is not None:
        scope = "transit-mixed-source-timing-resampled"
        for key in ("masterPcmSha256", "selectorPcmSha256"):
            if runs["fresh"][key] != runs["reopen"][key]:
                raise ValueError("Resampled playback changed after a fresh-process reopen.")
    return {"scope": scope, "sdkVersion": SDK_VERSION,
            "suiteSha256": pin, "sourceReasons": reasons, "runs": runs,
            **({"sampleRateHz": resampled_rate} if resampled_rate is not None else {})}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--note-origin", action="store_true", help="Check the instrument trace in three origin runs")
    mode.add_argument("--strict-timing", action="store_true", help="Verify fallback when timing proof is required")
    mode.add_argument("--resampled-rate", type=int, choices=(44100,), help="Check 44.1 kHz event timing and reopen")
    parser.add_argument("--device-label", default="No hardware (silent)", help="Expected device label in the capture")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.capture,
                                note_origin=args.note_origin, strict_timing=args.strict_timing,
                                device_label=args.device_label, resampled_rate=args.resampled_rate), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Mixed-preset Transit replay failed: {error}\n")


if __name__ == "__main__":
    main()
