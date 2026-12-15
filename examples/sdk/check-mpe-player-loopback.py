# SPDX-License-Identifier: MIT
"""Capture the Windows audio output of a separate MPE file player."""

import argparse
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import platform
import struct
import subprocess

from ostf_sdk import read_core_source_frame_positions


player_example = import_module("check-mpe-player")
reference = player_example.reference
RATE = player_example.RATE
PREROLL = RATE


def capture(player, observer, font, midi, destination):
    command = [str(player), "-n", "-i", "-C", "0", "-R", "0", "-g", "0.05",
               "-r", str(RATE), "-a", "wasapi", "-o", "synth.min-note-length=0",
               "-o", "player.timing-source=sample", str(font), str(midi)]
    with destination.with_suffix(".player.log").open("xb") as player_log:
        with subprocess.Popen(command, stdout=player_log, stderr=subprocess.STDOUT) as process:
            try:
                observed = subprocess.run([str(observer), "--capture-process", str(process.pid), str(destination)],
                                          capture_output=True, timeout=15)
                destination.with_suffix(".observer.log").write_bytes(observed.stdout + observed.stderr)
                observed.check_returncode()
                if process.wait(timeout=5):
                    raise ValueError("Player exited unsuccessfully.")
            finally:
                if process.poll() is None:
                    process.kill()
    receipt = json.loads(observed.stdout)
    if ((receipt["processId"], receipt["sampleRateHz"], receipt["channels"]) != (process.pid, RATE, 2)
            or receipt["timestampErrors"] or receipt["discontinuities"] or not receipt["packets"]):
        raise ValueError("Loopback identity, format or capture continuity differed.")
    if not 0 < receipt["frames"] <= RATE * 10:
        raise ValueError("Expected a bounded process capture.")
    with destination.open("rb") as sample_file:
        data = sample_file.read(receipt["frames"] * 8 + 1)
    if len(data) != receipt["frames"] * 8:
        raise ValueError("Capture length differs from the process receipt.")
    samples = struct.unpack(f"<{receipt['frames'] * 2}f", data)
    if not all(map(isfinite, samples)):
        raise ValueError("Loopback contains non-finite PCM.")
    return receipt, samples[::2], samples[1::2]


def aligned(receipt, left, right, second_onset):
    threshold = max(map(abs, left)) * 0.02
    onset = next((i for i, sample in enumerate(left) if abs(sample) > threshold), 0)
    other_onset = next((i for i, sample in enumerate(right) if abs(sample) > threshold), 0)
    if not (onset >= RATE // 8 and abs(other_onset - onset - second_onset) <= 256
            and onset + reference.FRAMES < receipt["frames"]):
        raise ValueError("The recording did not retain the expected preroll, second note and release window.")
    return (onset, other_onset, left[onset:onset + reference.FRAMES], right[onset:onset + reference.FRAMES])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plan", "player", "observer", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    player, observer = (path.resolve(strict=True) for path in (args.player, args.observer))
    archive, score, replay = reference.planner.read_replay_plan(args.plan)
    positions = read_core_source_frame_positions(score, sorted({row[0] for row in replay["messages"]}), RATE, len(score), 2000)
    frames = {pos.source_tick: pos.sample_frame * reference.STRETCH for pos in positions}
    trace = [(frames[tick], kind, raw) for tick, _, kind, raw in replay["messages"]]
    font_data = reference.test_soundfont()
    authorized, external = reference.authorize_soundfont(archive, font_data)
    args.output.mkdir()
    output = args.output.resolve()
    project, font = output / "external-soundfont.ostfp", output / "instrument.sf2"
    project.write_bytes(authorized)
    font.write_bytes(font_data)
    measurements = {}
    for name in ("performance", "without-pressure"):
        midi, pcm = output / f"{name}.mid", output / f"{name}.f32le"
        presented = trace if name == "performance" else [row for row in trace if row[1] != "pressure"]
        midi.write_bytes(player_example.standard_midi(presented, PREROLL))
        receipt, left, right = capture(player, observer, font, midi, pcm)
        onset, other_onset, left, right = aligned(receipt, left, right, frames[2])
        measurements[name] = {"capture": receipt, "alignedFirstNoteFrame": onset, "secondNoteFrame": other_onset,
                              "midiSha256": player_example.digest(midi), "pcmSha256": player_example.digest(pcm),
                              "left": left, "right": right}
    performance, control = measurements.values()
    interval = slice(frames[3] + 256, frames[4] - 256)
    left_ratio = reference.peak(performance["left"][interval]) / reference.peak(control["left"][interval])
    right_ratio = reference.peak(performance["right"][interval]) / reference.peak(control["right"][interval])
    if not (0.35 < left_ratio < 0.7 and 0.9 < right_ratio < 1.1):
        raise AssertionError(f"Expected attenuation in the addressed channel. Observed ratios {left_ratio}, {right_ratio}.")
    for measurement in measurements.values():
        for channel, end in (("left", frames[8]), ("right", frames[6])):
            gate = measurement[channel]
            if reference.peak(gate[end + 768:]) >= reference.peak(gate) * 0.02:
                raise AssertionError("A channel did not release in its expected time window.")
            del measurement[channel]
    if player_example.digest(font) != external["declaredSha256"]:
        raise ValueError("The offered SoundFont bytes changed.")
    result = {
        "mode": "windows-process-loopback", "sdkVersion": reference.planner.SDK_VERSION,
        "os": platform.system(), "architecture": platform.machine(),
        "playerVersion": subprocess.check_output([str(player), "--version"], timeout=10, text=True).splitlines()[0],
        "playerSha256": player_example.digest(player), "observerSha256": player_example.digest(observer),
        "archiveSha256": player_example.digest(project), "scoreSha256": replay["scoreSha256"],
        "externalSoundFont": external, "sourceTickFrames": frames, "prerollFrames": PREROLL,
        "pressurePeakRatios": {"left": left_ratio, "right": right_ratio},
        "runs": measurements,
    }
    encoded = json.dumps(result, indent=2) + "\n"
    (output / "report.json").write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
