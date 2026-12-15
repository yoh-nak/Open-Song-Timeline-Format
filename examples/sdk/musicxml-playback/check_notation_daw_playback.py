"""Compare a DAW's saved note gates and rendered onset pulses with the OSTFP."""

import argparse
import csv
from fractions import Fraction
from hashlib import sha256
from io import BytesIO, StringIO
import json
import math
from pathlib import Path
from shutil import copyfile
from struct import iter_unpack, unpack_from
import wave

from ostf_sdk import OstfpLimits, open_project, read_core_visit_note_window


FIXTURE = Path(__file__).with_name("notation-multipart")
LIMITS = OstfpLimits(max_archive_bytes=16 * 1024**2, max_members=256, max_expanded_bytes=16 * 1024**2)
TRACKS = ("piano", "cello")
DEFAULT_RATE = 48000
SAMPLE_RATES = (44100, DEFAULT_RATE)
BYTES_PER_FRAME = 6
ARCHIVE_NAME = "two-part-repeat.ostfp"
PHASES = ("before", "after")


def identity(data):
    return {"sha256": sha256(data).hexdigest(), "byteLength": len(data)}


def check_notes(data, expected, phase):
    rows = csv.DictReader(StringIO(data.decode("ascii"), newline=""))
    if rows.fieldnames != ["track", "pitch", "start", "end"]:
        raise ValueError(f"{phase}: expected track,pitch,start,end CSV fields")
    observed = {track: [] for track in TRACKS}
    for row in rows:
        if None in row or row["track"] not in observed or any(v is None for v in row.values()):
            raise ValueError(f"{phase}: invalid gate row {rows.line_num}")
        observed[row["track"]].append([int(row[key]) for key in ("start", "end", "pitch")])
    for track in TRACKS:
        if sorted(observed[track]) != sorted(expected[track]):
            raise ValueError(f"{phase}: saved note gates differ on {track}")


def exact_float32_pcm24(data, frames, phase, sample_rate):
    if len(data) < 12 or unpack_from("<4sI4s", data) != (b"RIFF", len(data) - 8, b"WAVE"):
        raise ValueError(f"{phase}: invalid RIFF WAVE header")
    expected_format = (3, 2, sample_rate, sample_rate * 8, 8, 32)
    format_seen = False
    samples = None
    offset = 12
    while offset < len(data):
        if len(data) - offset < 8:
            raise ValueError(f"{phase}: incomplete WAVE chunk header")
        kind, size = unpack_from("<4sI", data, offset)
        start = offset + 8
        offset = start + size + size % 2
        if offset > len(data):
            raise ValueError(f"{phase}: truncated WAVE chunk")
        if kind == b"fmt ":
            shape = unpack_from("<HHIIHH", data, start) if size >= 16 else ()
            # WAVE_FORMAT_EXTENSIBLE with 32 valid bits, front left/right and the IEEE Float subtype.
            extensible = (size == 40 and shape == (0xFFFE, *expected_format[1:])
                          and unpack_from("<HHI", data, start + 16) == (22, 32, 3)
                          and data[start + 24:start + 40] == bytes.fromhex("0300000000001000800000aa00389b71"))
            if format_seen or (shape != expected_format and not extensible):
                raise ValueError(f"{phase}: expected stereo Float32 at {sample_rate} Hz")
            format_seen = True
        elif kind == b"data":
            if not format_seen or samples is not None or size != frames * 8:
                raise ValueError(f"{phase}: expected one Float32 data chunk with {frames} frames")
            samples = memoryview(data)[start:start + size]
    if samples is None:
        raise ValueError(f"{phase}: missing Float32 data")
    pcm = bytearray()
    for index, (sample,) in enumerate(iter_unpack("<f", samples)):
        scaled = sample * (1 << 23)
        if not math.isfinite(scaled) or not -(1 << 23) <= scaled < (1 << 23) or not scaled.is_integer():
            raise ValueError(f"{phase}: Float32 sample {index} cannot be represented exactly as PCM24")
        pcm.extend(int(scaled).to_bytes(3, "little", signed=True))
    return bytes(pcm)


def check_pcm(data, expected_onsets, frames, to_frame, phase, sample_rate, *, tracks=TRACKS):
    try:
        with wave.open(BytesIO(data)) as source:
            if (source.getnchannels(), source.getsampwidth(), source.getframerate(), source.getnframes()) != (2, 3, sample_rate, frames):
                raise ValueError(f"{phase}: expected {frames} frames of stereo PCM24 at {sample_rate} Hz")
            pcm = source.readframes(frames)
    except wave.Error:
        pcm = exact_float32_pcm24(data, frames, phase, sample_rate)
    if len(pcm) != frames * BYTES_PER_FRAME:
        raise ValueError(f"{phase}: incomplete PCM")
    for index, track in enumerate(tracks):
        offset = index * 3
        measured = [[frame, int.from_bytes(sample, "little", signed=True)] for frame in range(frames)
                    if (sample := pcm[frame * BYTES_PER_FRAME + offset:frame * BYTES_PER_FRAME + offset + 3]) != b"\0\0\0"]
        expected = [[to_frame(tick), pitch * 65536] for tick, pitch in expected_onsets[track]]
        if measured != expected:
            raise ValueError(f"{phase}: rendered pulses differ on {track}: expected {expected}, observed {measured[:17]}")
    return pcm


def verify(archive, capture, sample_rate=DEFAULT_RATE):
    if sample_rate not in SAMPLE_RATES:
        raise ValueError("Capture rate must be 44100 or 48000 Hz")
    baseline = json.loads((FIXTURE / "expected.json").read_bytes())
    for name, key in (("export.musicxml", "musicXmlSha256"), ("playback.mid", "midiSha256")):
        if identity((FIXTURE / name).read_bytes())["sha256"] != baseline[key]:
            raise ValueError(f"Fixture identity changed: {name}")
    project = open_project(archive, LIMITS)
    score = project.score.original.copy_bytes()
    core = json.loads(score)
    ppq = baseline["ppq"]
    if core["ppq"] != ppq or core["timeline"]["tempoChanges"] != [{"at": 0, "bpm": 108}]:
        raise ValueError("Expected a 480 PPQ score at constant 108 BPM")

    def to_frame(tick):
        return round(Fraction(tick * sample_rate * 60, ppq * 108))

    gates = read_core_visit_note_window(score, "from-musicxml", 0, 8 * ppq, 65536, 5000)
    onsets = baseline["noteOnsetsByTrack"]
    if len(gates) != sum(len(rows) for rows in onsets.values()):
        raise ValueError("Unexpected number of SDK Visit gates")
    expected = {track: [[gate.performance_start_tick, gate.performance_end_tick, gate.note.pitch]
                        for gate in gates if gate.note.track_id == track] for track in TRACKS}
    if any([[start, pitch] for start, _, pitch in expected[track]] != onsets[track] for track in TRACKS):
        raise ValueError("SDK Visit onsets differ from the notation application's MIDI")
    frames = to_frame(8 * ppq)
    phases = {}
    for phase in PHASES:
        notes = (capture / f"{phase}.csv").read_bytes()
        wav = (capture / f"{phase}.wav").read_bytes()
        check_notes(notes, expected, phase)
        pcm = check_pcm(wav, onsets, frames, to_frame, phase, sample_rate)
        phases[phase] = {"noteGates": identity(notes), "wav": identity(wav), "pcm": identity(pcm)}
    if phases["before"]["pcm"] != phases["after"]["pcm"]:
        raise ValueError("PCM differs after reopening the DAW project")
    return {"archive": identity(archive), "referenceMidiSha256": baseline["midiSha256"],
            "sampleRate": sample_rate, "frameCount": frames, "noteOnsetsByTrack": onsets, "captures": phases}


def verify_pair(archive, primary_dir, peer_dir, sample_rate):
    primary = verify(archive, primary_dir, sample_rate)
    peer = verify(archive, peer_dir, sample_rate)
    pcm = primary["captures"]["before"]["pcm"]
    if pcm != peer["captures"]["before"]["pcm"]:
        raise ValueError("PCM differs between the two DAW captures")
    return {"sharedPcm": pcm, "primary": primary, "peer": peer}


def verify_suite(directory, retain=None):
    archive = (directory / ARCHIVE_NAME).read_bytes()
    report = {}
    files = {Path(ARCHIVE_NAME): identity(archive)}
    for sample_rate in SAMPLE_RATES:
        subdir = Path(str(sample_rate))
        comparison = verify_pair(archive, directory / subdir / "primary", directory / subdir / "peer", sample_rate)
        for host in ("primary", "peer"):
            for phase in PHASES:
                native_project = subdir / host / f"{phase}.project"
                capture = comparison[host]["captures"][phase]
                capture["nativeProject"] = identity((directory / native_project).read_bytes())
                files[native_project] = capture["nativeProject"]
                files[subdir / host / f"{phase}.csv"] = capture["noteGates"]
                files[subdir / host / f"{phase}.wav"] = capture["wav"]
        report[str(sample_rate)] = comparison
    if retain is not None:
        retain.mkdir()
        for relative, expected in files.items():
            destination = retain / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            copyfile(directory / relative, destination)
            if identity(destination.read_bytes()) != expected:
                raise ValueError(f"Capture changed during retention: {relative}")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?")
    parser.add_argument("capture", type=Path, nargs="?")
    parser.add_argument("--peer-capture", type=Path, help="Compare a second DAW's save/reopen capture")
    parser.add_argument("--sample-rate", type=int, choices=SAMPLE_RATES, help="Capture rate in Hz (default: 48000)")
    parser.add_argument("--suite", type=Path, help="Verify both rates in a retained capture directory")
    parser.add_argument("--retain", type=Path, help="Copy the verified suite to a new evidence directory")
    args = parser.parse_args()
    if args.suite is not None:
        if any((args.archive, args.capture, args.peer_capture, args.sample_rate)):
            parser.error("--suite already specifies the archive, captures and sample rates")
        report = verify_suite(args.suite, args.retain)
    else:
        if args.archive is None or args.capture is None or args.retain is not None:
            parser.error("Supply archive and capture, or use --suite with optional --retain")
        archive = args.archive.read_bytes()
        sample_rate = args.sample_rate or DEFAULT_RATE
        if args.peer_capture is None:
            report = verify(archive, args.capture, sample_rate)
        else:
            report = verify_pair(archive, args.capture, args.peer_capture, sample_rate)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
