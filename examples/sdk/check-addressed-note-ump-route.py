# SPDX-License-Identifier: MIT
"""Replay the saved two-note score through the standalone MIDI 2.0 receiver."""

from argparse import ArgumentParser
from importlib import import_module
from itertools import zip_longest
import json
from math import pi, sin
import os
from pathlib import Path
import platform
import struct
from subprocess import TimeoutExpired, run
from sysconfig import get_platform

from ostf_sdk import SDK_VERSION, inspect_edition_ostfp, package_score, read_core_source_frame_positions

mpe = import_module("check-addressed-note-mpe-route")
ump = import_module("check-midi2-note-rotation")
native = mpe.native
TOLERANCE = 2e-7
CLIP_MAGIC = b"SMF2CLIP"
CLIP_PPQ = 24000
CLIP_TEMPO_10NS = 50_000_000
DELTA = 0x00400000
DELTA_MASK = 0xfffff
START_CLIP = 0xf0200000
END_CLIP = 0xf0210000
# 120 BPM and 24,000 ticks per quarter map a clip tick to one 48 kHz frame.
CLIP_HEADER = (DELTA, 0x00300000 | CLIP_PPQ, DELTA, 0xd4100000, CLIP_TEMPO_10NS, 0, 0,
               DELTA, START_CLIP, 0, 0, 0)


class ClipPacketMismatch(ValueError):
    def __init__(self, index, expected, actual):
        cause = "The reopened clip changed the UMP words or timed event order."
        super().__init__(cause)
        frame, header, _ = expected or actual
        self.diagnostic = {
            "code": "UMP_CLIP_PACKET_MISMATCH", "pointer": f"/packets/{index}", "cause": cause,
            "targetId": f"note-index-{(header >> 8) & 127}",
            "frame": frame, "expected": expected, "actual": actual,
            "target": {"group": (header >> 24) & 15, "channel": 1 + ((header >> 16) & 15),
                       "noteIndex": (header >> 8) & 127},
        }


def verify_clip_packets(clip, expected, *, allow_legacy_capture_clock=False):
    observed = read_clip(clip, allow_legacy_capture_clock=allow_legacy_capture_clock)
    for index, (planned, delivered) in enumerate(zip_longest(expected, observed)):
        if planned != delivered:
            raise ClipPacketMismatch(index, planned, delivered)



def prepare(score):
    plan = ump.prepare(score, ump.HOST)
    if plan["status"] != "prepared":
        raise ValueError(plan["diagnostic"])
    packets = plan["packets"]
    ticks = sorted({packet["sourceTick"] for packet in packets})
    positions = read_core_source_frame_positions(score, ticks, native.RATE, len(score), 2000)
    if any(position.denominator != "1" for position in positions):
        raise ValueError("The fixture requires exact sample positions.")
    frames = {position.source_tick: position.sample_frame * mpe.FRAME_SCALE for position in positions}
    return [(frames[row["sourceTick"]], *row["words"]) for row in packets], plan["losses"]


def packet_text(packets):
    return "".join(f"{frame} {header:08x} {value:08x}\n" for frame, header, value in packets)


def render(executable, packets, *, refused=False, clap_module=None):
    args = [str(executable), "--addressed-audition"]
    if clap_module is not None:
        args = [str(executable), str(clap_module), "--sine-ump-adoption"]
    result = run(args, input=packet_text(packets), text=True,
                 capture_output=True, timeout=20, check=False)
    if refused:
        if result.returncode != (3 if clap_module is not None else 1) or result.stdout:
            raise ValueError("The receiver did not refuse the malformed route atomically.")
        return None
    if result.returncode:
        raise ValueError(f"The receiver failed: {result.stderr.strip()}")
    # The CLI serializes binary32 with enough digits for round-trip equality.
    pcm = b"".join(struct.pack("<f", float(sample)) for sample in result.stdout.split())
    if len(pcm) != native.FRAMES * 4:
        raise ValueError("The receiver returned an unexpected number of frames.")
    return pcm


def observe_clap(host, module, packets):
    result = run([str(host), str(module), "--sine-ump-process-check"], input=packet_text(packets),
                 text=True, capture_output=True, timeout=20, check=False)
    if result.returncode:
        raise ValueError(f"The CLAP process observation failed: {result.stderr.strip()}")
    observed = json.loads(result.stdout)
    if (observed["callbackCount"] != 17 or observed["sampleRateHz"] != native.RATE
            or any(observed[key] <= 0 for key in ("controlAllocations", "controlFrees", "controlReadOperations"))
            or any(observed[key] != 0 for key in
                   ("crtAllocations", "crtFrees", "readOperations", "writeOperations", "otherOperations"))):
        raise ValueError("The CLAP callback or calibration counters did not match the observation conditions.")
    return observed


def capture_reference(host, module, directory, packets):
    directory.mkdir()
    for phase in ("before", "reopened"):
        target = directory / phase
        target.mkdir()
        env = {**os.environ, "OSTF_CLAP_NOTE_TRACE_DIR": str(target.resolve()),
               "OSTF_CLAP_CALLBACK_PCM": "1", "OSTF_CLAP_CALLBACK_TIMING": "1"}
        result = run([str(host), str(module), "--sine-ump-capture"], input=packet_text(packets),
                     text=True, capture_output=True, timeout=20, check=False, env=env)
        if result.returncode or not all((target / name).is_file() for name in ("notes-0.json", "notes-0.f32")):
            raise ValueError(f"Missing {phase} trace. Use a CLAP module built with note tracing enabled.")


def clip_bytes(packets):
    words = list(CLIP_HEADER)
    previous = 0
    for frame, header, value in packets:
        words.extend((DELTA | (frame - previous), header, value))
        previous = frame
    words.extend((DELTA | (native.FRAMES - previous), END_CLIP, 0, 0, 0))
    return CLIP_MAGIC + struct.pack(f">{len(words)}I", *words)


def read_clip(data, *, allow_legacy_capture_clock=False):
    """Read only the fixed audition clip profile, including its timing and tail."""
    if not data.startswith(CLIP_MAGIC) or len(data) % 4 or len(data) > 4096:
        raise ValueError("Expected a bounded MIDI 2.0 audition Clip File.")
    words = [row[0] for row in struct.iter_unpack(">I", data[len(CLIP_MAGIC):])]
    header = tuple(words[:len(CLIP_HEADER)])
    # Early retained reference captures scheduled the packets directly by frame.
    # Their attached clip carried a tenfold tempo error and cannot qualify a saved clock.
    legacy = CLIP_HEADER[:4] + (5_000_000,) + CLIP_HEADER[5:]
    if header != CLIP_HEADER and not (allow_legacy_capture_clock and header == legacy):
        raise ValueError("The clip tempo, timing resolution or start differs from the audition profile.")
    frame = 0
    packets = []
    index = len(CLIP_HEADER)
    timestamp_seen = False
    while index < len(words):
        word = words[index]
        if word & ~DELTA_MASK == DELTA:
            frame += word & DELTA_MASK
            timestamp_seen = True
            index += 1
        elif timestamp_seen and word >> 28 == 4 and index + 1 < len(words) and frame < native.FRAMES:
            packets.append((frame, word, words[index + 1]))
            index += 2
        elif timestamp_seen and frame == native.FRAMES and words[index:] == [END_CLIP, 0, 0, 0]:
            return packets
        else:
            break
    raise ValueError("The clip sequence or end frame differs from the audition profile.")


def expected_signal():
    # Independently specified gains for the fixture's velocities (64 and 96)
    # and pressure (32) after MIDI 2.0 scaling.
    step = 2 * pi * 440 / native.RATE
    for frame in range(native.FRAMES):
        first = sin(step * frame) * (0x8000 / 0xffff) if frame < 4800 else 0.0
        second = sin(step * (frame - 2400)) * (0xc104 / 0xffff) if 2400 <= frame < 7200 else 0.0
        if frame >= 3600:
            first *= 0x40000000 / 0xffffffff
        yield (first + second,)


def measure(pcm):
    return native.playback.check_signal(expected_signal(), struct.iter_unpack("<f", pcm), TOLERANCE)


def verify(receiver, score, archived_score, clip=None, clap=None, clap_observe=False):
    packets, losses = prepare(score)
    reopened, reopened_losses = prepare(archived_score)
    if score != archived_score or packets != reopened or losses != reopened_losses:
        raise ValueError("Reopening the package changed the Score or UMP plan.")
    if clip is not None:
        verify_clip_packets(clip, packets)
    before, after = render(receiver, packets), render(receiver, reopened)
    result = measure(before)
    if before != after or result["firstDifference"] is not None:
        raise ValueError(f"The UMP audio differs from the independent reference or the reopened run: {result}")
    render(receiver, packets[1:], refused=True)
    shifted = [(frame, header ^ 0x100 if (header >> 20) & 0xf == 10 else header, value)
               for frame, header, value in packets]
    mismatch = measure(render(receiver, shifted))["firstDifference"]
    if mismatch is None or not 3600 <= mismatch["frame"] < 4800:
        raise ValueError("Expected the valid but misaddressed pressure to change the overlapping voices.")
    report = {
        "status": "matched", "scope": "standalone-offline-ump-receiver", "sdkVersion": SDK_VERSION,
        "platform": platform.system(), "architecture": platform.machine() or get_platform(),
        "receiver": native.playback.binary_identity(receiver), "score": native.playback.identify(score),
        "rateHz": native.RATE, "frames": native.FRAMES, "frameScale": mpe.FRAME_SCALE,
        "packets": packets, "losses": losses, "pcm": native.playback.identify(before),
        "peakAbsoluteError": result["peakAbsoluteError"], "tolerance": TOLERANCE,
        "reopen": {"scoreBytes": True, "packetWords": True, "pcmBytes": True},
        "missingResetRefused": True, "wrongNoteIndexFirstDifference": mismatch,
    }
    if clip is not None:
        report["reopenedClip"] = native.playback.identify(clip)
    if clap is not None:
        host, module = clap
        plugin_pcm = render(host, packets, clap_module=module)
        plugin_reopened = render(host, reopened, clap_module=module)
        reference_pcm = b"".join(struct.pack("<f", sample / 8) for (sample,) in struct.iter_unpack("<f", before))
        if plugin_pcm != plugin_reopened or plugin_pcm != reference_pcm:
            raise ValueError("The CLAP MIDI 2.0 callbacks differ from the reopened or standalone PCM.")
        render(host, packets[1:], refused=True, clap_module=module)
        wrong_target_pcm = render(host, shifted, clap_module=module)
        touched = next((frame for frame in range(native.FRAMES)
                        if plugin_pcm[frame * 4:frame * 4 + 4] != wrong_target_pcm[frame * 4:frame * 4 + 4]), None)
        if touched is None or not 3600 <= touched < 4800:
            raise ValueError("Changing the MIDI 2.0 Note Index did not affect the expected CLAP output window.")
        report["clap"] = {
            "scope": "reference-host-process-callback", "dialect": "midi2",
            "host": native.playback.binary_identity(host), "module": native.playback.binary_identity(module),
            "pcm": native.playback.identify(plugin_pcm), "referenceOutputGain": 0.125,
            "stereoChannelsEqual": True, "partitionsEqual": True,
            "reopenedPcmBytesEqual": True, "missingResetRefused": True, "wrongNoteIndexFirstChangedFrame": touched,
        }
        if clap_observe:
            report["clap"]["processObservation"] = observe_clap(host, module, packets)
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("receiver", nargs="?", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write-clip", type=Path, help="Export the fixed audition as a MIDI 2.0 Clip File")
    mode.add_argument("--write-packets", type=Path,
                      help="Export the audition as frame and two hexadecimal UMP words per line")
    mode.add_argument("--clip", type=Path, help="Check an externally reopened audition Clip File")
    parser.add_argument("--clap", nargs=2, metavar=("HOST", "MODULE"), type=Path,
                        help="Also check the explicit MIDI 2.0 note port in the CLAP reference host")
    parser.add_argument("--clap-observe", action="store_true",
                        help="Measure heap and I/O in the Windows shared Debug CRT reference callback")
    parser.add_argument("--capture-reference", type=Path,
                        help="Write paired callback traces from fresh reference host processes to a new directory")
    args = parser.parse_args()
    if bool(args.receiver) == bool(args.write_clip or args.write_packets):
        parser.error("Supply the receiver, --write-clip or --write-packets.")
    if args.clap and not args.receiver:
        parser.error("--clap requires a standalone receiver for the PCM comparison.")
    if args.clap_observe and not args.clap:
        parser.error("--clap-observe requires --clap.")
    if args.capture_reference and not args.clap:
        parser.error("--capture-reference requires --clap.")
    try:
        score = (mpe.HERE / "stacked-notes.ostf").read_bytes()
        if args.write_clip:
            data = clip_bytes(prepare(score)[0])
            with args.write_clip.open("xb") as stream:
                stream.write(data)
            return
        if args.write_packets:
            with args.write_packets.open("x", encoding="ascii", newline="\n") as stream:
                stream.write(packet_text(prepare(score)[0]))
            return
        archive = package_score(score, ump.LIMITS, "addressed-audition", "Two voices on A4").original.copy_bytes()
        reopened = inspect_edition_ostfp(archive, ump.LIMITS).score.original.copy_bytes()
        clip = native.read_bounded(args.clip, 4096) if args.clip else None
        clap = tuple(path.resolve(strict=True) for path in args.clap) if args.clap else None
        report = verify(args.receiver.resolve(strict=True), score, reopened, clip, clap, args.clap_observe)
        if args.capture_reference:
            capture_reference(*clap, args.capture_reference, report["packets"])
        report["archive"] = native.playback.identify(archive)
    except ClipPacketMismatch as error:
        parser.exit(1, json.dumps(error.diagnostic) + "\n")
    except (OSError, OverflowError, TimeoutExpired, ValueError) as error:
        parser.exit(1, f"Could not verify the addressed UMP route: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
