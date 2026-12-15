# SPDX-License-Identifier: MIT
"""Check the SDK's stacked-note audition in the standalone CLAP host."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, read_core_midi_event_window, read_core_source_frame_positions, read_core_visit_note_window


SOURCE = Path(__file__).with_name("stacked-notes.ostf")
RATE = 48000
STRETCH = 256
CHECKS = 2000


def stacked_note_inputs(source):
    size = len(source)
    gates = read_core_visit_note_window(source, "stacked-plan", 0, 8, size, CHECKS)
    first, second = gates
    pressure, = read_core_midi_event_window(source, "lead", "stacked", 0, 8, size, CHECKS)
    if (pressure.type != "polyPressure" or pressure.target_note_id != first.note.id
            or pressure.pitch != first.note.pitch or first.note.pitch != second.note.pitch):
        raise ValueError("Expected two same-pitch notes and pressure targeting the first.")
    return [gate.note for gate in gates], pressure


def audition_plan(source):
    notes, pressure = stacked_note_inputs(source)
    size = len(source)
    ticks = sorted({pressure.start_tick} | {tick for note in notes for tick in (note.start_tick, note.end_tick)})
    positions = read_core_source_frame_positions(source, ticks, RATE, size, CHECKS)
    if any(row.denominator != "1" for row in positions):
        raise ValueError("The audition fixture needs exact Source Tick to frame positions.")
    frames = {row.source_tick: row.sample_frame * STRETCH for row in positions}
    lines = ["OSTF-CLAP-STACKED-1"]
    for note_id, note in enumerate(notes, 1):
        lines.append(f"{note_id} {note.pitch} {note.velocity} {frames[note.start_tick]} {frames[note.end_tick]}")
    lines.append(f"{frames[pressure.start_tick]} {pressure.value}")
    return "\n".join(lines) + "\n", frames, {str(index): note.id for index, note in enumerate(notes, 1)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", type=Path, help="Trusted local portable_dsp_clap_test executable")
    parser.add_argument("plugin", type=Path, help="Trusted local portable_dsp_sine_native_clap module")
    parser.add_argument("--export", type=Path, help="New directory for the generated plan and JSON report")
    args = parser.parse_args()
    source = SOURCE.read_bytes()
    plan, frames, ids = audition_plan(source)
    command = [str(args.host.resolve(strict=True)), str(args.plugin.resolve(strict=True)), "--sine-native-adoption"]
    with TemporaryDirectory() as directory:
        path = Path(directory) / "stacked.txt"
        path.write_text(plan, encoding="ascii")
        output = subprocess.run([*command, str(path)], capture_output=True, check=True, timeout=30)
        observed = json.loads(output.stdout)
        path.write_text(plan.replace("OSTF-CLAP-STACKED-1", "different-version"), encoding="ascii")
        rejected = subprocess.run([*command, str(path)], capture_output=True, check=False, timeout=30)
        if rejected.returncode != 3 or rejected.stdout:
            raise AssertionError("The native host accepted an incompatible plan.")
    if (observed["endedBeforeCancel"], observed["cancelledNoteId"], observed["unaffectedNoteId"]) != (1, 2, 99):
        raise AssertionError("The native host reported an unexpected cancellation scope.")
    report = {
        "sdkVersion": SDK_VERSION, "scoreSha256": sha256(source).hexdigest(),
        "hostSha256": sha256(args.host.read_bytes()).hexdigest(), "pluginSha256": sha256(args.plugin.read_bytes()).hexdigest(),
        "auditionTimeScale": STRETCH, "auditionFramesBySourceTick": frames, "clapNoteIds": ids,
        "pressureMapping": "note-specific CLAP Volume ratio = saved pressure / 127",
        "incompatiblePlanRejected": True, "nativeHost": observed,
    }
    rendered = json.dumps(report, indent=2)
    if args.export:
        args.export.mkdir()
        (args.export / "stacked.txt").write_text(plan, encoding="ascii")
        (args.export / "report.json").write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
