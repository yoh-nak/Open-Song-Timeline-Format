# SPDX-License-Identifier: MIT
"""Replay both accepted MIDI routes independently from the same saved Score."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory

from ostf_sdk import OstfpLimits, inspect_edition_ostfp, package_score, read_core_source_frame_positions


def verify_mpe(fluid, library, font, messages, frames):
    synth = fluid.FluidSynth(library)
    trace = [(frames[tick], raw) for tick, _, _, raw in messages]
    without_pressure = [message for message, row in zip(trace, messages) if row[2] != "pressure"]
    left, right = synth.render(font, trace)
    plain_left, plain_right = synth.render(font, without_pressure)
    start, end = frames[3], frames[4]
    other_member_exact = pack(f"<{len(right)}f", *right) == pack(f"<{len(right)}f", *plain_right)
    if left[:start] != plain_left[:start] or not other_member_exact:
        raise ValueError("MPE pressure changed an earlier sample or the other member.")
    pressed = fluid.peak(left[start + 128:end])
    unpressed = fluid.peak(plain_left[start + 128:end])
    if not 0 < pressed < unpressed * 0.8 or fluid.peak(right[start:end]) <= 0:
        raise ValueError("Expected audible attenuation of the first voice during overlap.")
    pcm = pack(f"<{fluid.FRAMES * 2}f", *left, *right)
    return {
        "receiverVersion": synth.lib.fluid_version_str().decode("ascii"),
        "receiverSha256": sha256(library.read_bytes()).hexdigest(),
        "frames": fluid.FRAMES,
        "pressedPeak": pressed,
        "unpressedPeak": unpressed,
        "otherMemberByteExact": other_member_exact,
        "pcmSha256": sha256(pcm).hexdigest(),
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("fluidsynth", type=Path, help="Trusted FluidSynth shared library")
    parser.add_argument("ump_receiver", type=Path, help="Trusted standalone MIDI 2.0 reference receiver")
    parser.add_argument("--clap", type=Path, nargs=2, metavar=("HOST", "MODULE"),
                        help="Also execute the MIDI 2.0 route in the trusted CLAP reference host")
    parser.add_argument("--host-evidence", type=Path, nargs=2, metavar=("MPE_ISOLATION", "UMP_CONTRAST"),
                        help="Replay saved MPE and MIDI 2.0 host captures for this Score")
    parser.add_argument("--host-export-evidence", type=Path,
                        help="Verify a native DAW save and its MIDI 2.0 exports against this audition")
    parser.add_argument("--require-lossless-host-export", action="store_true",
                        help="Fail if the host export changes the audition, even if the changes survive reopening")
    args = parser.parse_args()
    if args.require_lossless_host_export and not args.host_export_evidence:
        parser.error("--require-lossless-host-export requires --host-export-evidence.")
    preflight = import_module("check-midi-expression-preflight")
    ump = import_module("check-addressed-note-ump-route")
    fluid = import_module("check-mpe-fluidsynth")
    source = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
    archive = package_score(source, limits, "expression-receivers", "Expression receivers").original.copy_bytes()
    reopened = inspect_edition_ostfp(archive, limits).score.original.copy_bytes()
    plan = preflight.build_report(source)
    reloaded_plan = preflight.build_report(reopened)
    if source != reopened or reloaded_plan != plan:
        raise ValueError("Reopening the Score changed the route preflight.")
    routes = plan["routes"]
    ticks = sorted({tick for tick, _, _, _ in routes["mpe"]["messages"]})
    positions = read_core_source_frame_positions(reopened, ticks, fluid.RATE, len(reopened), 2000)
    if any(position.denominator != "1" for position in positions):
        raise ValueError("The shared audition requires exact sample positions.")
    frames = {position.source_tick: position.sample_frame * ump.mpe.FRAME_SCALE for position in positions}
    packets, losses = ump.prepare(reopened)
    expected = [(frames[row["sourceTick"]], *row["words"]) for row in routes["midi2Ump"]["packets"]]
    if packets != expected or losses != routes["midi2Ump"]["losses"]:
        raise ValueError("The receiving UMP route differs from preflight.")
    clap = tuple(path.resolve(strict=True) for path in args.clap) if args.clap else None
    ump_result = ump.verify(args.ump_receiver.resolve(strict=True), source, reopened, clap=clap)

    with TemporaryDirectory(prefix="ostf-expression-") as directory:
        font = Path(directory) / "sine.sf2"
        font.write_bytes(fluid.test_soundfont())
        library = args.fluidsynth.resolve(strict=True)
        mpe_result = verify_mpe(fluid, library, font, routes["mpe"]["messages"], frames)
        reopened_mpe = verify_mpe(fluid, library, font, reloaded_plan["routes"]["mpe"]["messages"], frames)
        if mpe_result != reopened_mpe:
            raise ValueError("Reopening the Score changed the MPE audio.")

    result = {
        "sdkVersion": plan["sdkVersion"],
        "scoreSha256": plan["scoreSha256"],
        "sampleRate": fluid.RATE,
        "sourceTickFrames": frames,
        "midi1SameChannel": routes["midi1SameChannel"],
        "mpe": {**mpe_result, "reopenedPcmByteExact": True},
        "midi2Ump": ump_result,
    }
    if args.host_evidence:
        mpe_evidence, ump_evidence = args.host_evidence
        mpe_host = import_module("check-addressed-note-mpe-route")
        ump_capture = import_module("check-addressed-note-ump-capture")
        planned_mpe = [(frames[tick], note, kind, message) for tick, note, kind, message in routes["mpe"]["messages"]]
        if mpe_host.fixture_plan(reopened) != planned_mpe:
            raise ValueError("The host MPE plan differs from the receiver preflight.")
        try:
            result["hostEvidence"] = {
                "scope": "retained-callback-replay",
                "mpe": mpe_host.replay_isolation_evidence(mpe_evidence, reopened),
                "midi2Ump": ump_capture.replay_contrast(ump_evidence, score=reopened),
            }
        except ump.ClipPacketMismatch as error:
            parser.exit(1, json.dumps(error.diagnostic) + "\n")
    if args.host_export_evidence:
        exporter = import_module("check-addressed-ump-file-reopen")
        try:
            result["hostExportEvidence"] = exporter.replay_capture(
                args.host_export_evidence, detailed=True, expected_packets=packets
            )
        except ump.ClipPacketMismatch as error:
            parser.exit(1, json.dumps(error.diagnostic) + "\n")
    print(json.dumps(result, indent=2))
    return int(args.require_lossless_host_export and not result["hostExportEvidence"]["losslessAudition"])


if __name__ == "__main__":
    raise SystemExit(main())
