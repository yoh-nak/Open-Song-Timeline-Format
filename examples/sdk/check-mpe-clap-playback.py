# SPDX-License-Identifier: MIT
"""Play the verified OSTF MPE fixture through the CLAP reference instrument."""

import argparse
from hashlib import file_digest, sha256
from importlib import import_module
import json
from pathlib import Path
import subprocess

from ostf_sdk import SDK_VERSION, read_core_source_frame_positions


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="Output directory from check-mpe-adoption.py")
    parser.add_argument("host", type=Path, help="Trusted CLAP reference host")
    parser.add_argument("module", type=Path, help="Trusted scoped MPE CLAP instrument")
    parser.add_argument("--midi-output", type=Path, help="Save the verified MIDI fixture for DAW import")
    parser.add_argument("--reuse-delay-control", action="store_true",
                        help="Export a separate MIDI control delaying the third reset and onset by one frame")
    parser.add_argument("--observe-process", action="store_true",
                        help="Require calibrated Windows Debug CRT heap and process I/O measurements")
    args = parser.parse_args()
    if args.reuse_delay_control and not args.midi_output:
        parser.error("--reuse-delay-control requires --midi-output")

    planner = import_module("check-mpe-adoption")
    archive, score, replay = planner.read_replay_plan(args.plan)
    notes = replay["messages"]
    rate, stretch = 48000, 1024
    positions = read_core_source_frame_positions(score, sorted({row[0] for row in notes}), rate, len(score), 2000)
    if any(position.denominator != "1" for position in positions):
        raise ValueError("The MPE audition fixture requires exact audio-frame positions.")
    frames = {position.source_tick: position.sample_frame * stretch for position in positions}
    packets = [(frames[tick], *(data if len(data) == 3 else [*data, 0])) for tick, _, _, data in notes]
    payload = "".join(" ".join(map(str, packet)) + "\n" for packet in packets)
    completed = subprocess.run(
        [str(args.host.resolve(strict=True)), str(args.module.resolve(strict=True)),
         "--sine-mpe-process-check" if args.observe_process else "--sine-mpe-adoption"],
        input=payload, text=True, capture_output=True, timeout=30,
    )
    if completed.returncode:
        reason = completed.stderr.strip() or f"CLAP reference host refused the check ({completed.returncode})."
        raise SystemExit(reason)
    if args.observe_process:
        audition, observation = (json.loads(line) for line in completed.stdout.splitlines())
    else:
        audition, observation = json.loads(completed.stdout), None
    if args.midi_output:
        player = import_module("check-mpe-player")
        midi_plan = [(frames[tick], note_id, kind, data) for tick, note_id, kind, data in notes]
        if args.reuse_delay_control:
            midi_plan = import_module("check-mpe-clap-delivery").delay_reuse_for_control(midi_plan)
        messages = [(frame, note_id, data) for frame, note_id, _, data in midi_plan]
        with args.midi_output.open("xb") as output:
            output.write(player.standard_midi(messages, stereo_pan=False))
    report = {"sdkVersion": SDK_VERSION, "archiveSha256": sha256(archive).hexdigest(),
              "scoreSha256": replay["scoreSha256"], "hostSha256": digest(args.host),
              "moduleSha256": digest(args.module), "framesBySourceTick": frames,
              "matchedPacketCount": len(packets), "instrument": audition}
    if observation is not None:
        report["callbackObservation"] = observation
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
