"""Check standalone stereo pair import using real mode exports and invalid copies."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import hashlib
from itertools import groupby
import json
import math
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
from unittest.mock import Mock
import wave

from check_track_session import reject
from check_wav_host import fixture, FRAMES, ORIGIN
from export_modes import export_hpss_mode
from hpss_modes import prepare_hpss_modes
import import_modes
from import_modes import StereoPair
from track_set import TrackSet, require

START = ORIGIN + 101


def verify(folder, mode):
    sha = hashlib.sha256((folder/"pair.json").read_bytes()).hexdigest()
    summary = json.loads(subprocess.check_output(
        [sys.executable, "-I", "-S", "import_modes.py", folder.name, "--expected-sha256", sha],
        cwd=folder.parent))
    require(summary == dict(input_start=str(ORIGIN), timeline_start=str(START), rate=48000,
                            frames=FRAMES, mode=mode, manifest_sha256=sha), "CLI clocks")
    wav = {role: (folder/(role+".wav")).read_bytes()[58:] for role in ("harmonic", "percussive")}
    with StereoPair.open(folder, expected_sha256=sha) as pair:
        # All subsequent reads must come from the verified snapshots.
        moved = folder.rename(folder.with_name(mode+"-away"))
        try:
            for size in (4093, 65536):
                total = FRAMES+103
                received = {k: bytearray() for k in wav}
                for pos in range(0, total, size):
                    n = min(size, total-pos)
                    w = pair.read(START-13+pos, n)
                    require(w.start == START-13+pos and w.frames == n, "Wrong window")
                    for k in wav:
                        received[k].extend(struct.pack(f"<{2*n}f", *getattr(w, k)))
                for k in wav:
                    require(received[k] == bytes(13*8)+wav[k]+bytes(90*8), "Window drift")
            require(pair.read(0, 3).harmonic == (0.0,)*6, "Missing leading silence")
            require(pair.read(START+FRAMES, 1).percussive == (0.0,)*2, "Missing end silence")
            for args in ((0, 0), (0, 65537), (-1, 1), (2**64-1, 1), (True, 1)):
                reject(lambda: pair.read(*args))
        finally:
            moved.rename(folder)
    reject(lambda: pair.read(0, 1))


def selections(pair, source, dry, a, b):
    # Absolute positions above 2**54 must not be rounded via floating-point seconds.
    ranges = ((-13, 14), (FRAMES-1, 91), (65530, 17), (4091, 9), (0, FRAMES),
              (231, 1), (-13, FRAMES+103))
    with pair.open_reference(source) as ref:
        moved = source.rename(source.with_suffix(".away"))
        try:
            for offset, length in ranges:
                lo, hi = max(0, offset), min(FRAMES, offset+length)
                r = ref.measure(START+offset, length, block=4093, limit=0.00001)
                require((r["timeline_start"], r["input_start"], r["frames"]) ==
                        (str(START+lo), str(ORIGIN+lo), hi-lo), "Selection clock")
                for ch, side in enumerate(("left", "right")):
                    errors = [abs(dry[i]/32768-(a[i]+b[i])) for i in range(2*lo+ch, 2*hi, 2)]
                    peak = max(errors)
                    first = lo+errors.index(peak)
                    rms = math.sqrt(math.fsum(x*x for x in errors)/(hi-lo))
                    row = r[side]
                    require(row["peak"] == peak and math.isclose(row["rms"], rms, rel_tol=1e-13)
                            and row["peak_input_frame"] == str(ORIGIN+first)
                            and row["peak_timeline_frame"] == str(START+first)
                            and row["over_limit"] == sum(x > 0.00001 for x in errors),
                            "Selection error or peak drift")
            for args in ((START, None), (None, 4), (START-8, 8), (START+FRAMES, 1),
                         (START, 0), (START, True), (-1, 1), (2**64-1, 1)):
                reject(lambda: ref.measure(*args))
            cancel = Mock(side_effect=[None, InterruptedError])
            reject(lambda: ref.measure(START+4091, 9, block=3, checkpoint=cancel), InterruptedError)
            require(ref.measure(START-13, FRAMES+103, block=4093, limit=0.00001) == r,
                    "Retry did not reset source position")
        finally:
            moved.rename(source)
    reject(lambda: ref.measure(START, 1))
    require(pair.measure_reconstruction(source, start=START-13, frames=FRAMES+103,
                                        block=4093, limit=0.00001) == r, "One-shot drift")
    print(pair.mode, len(ranges), "selections, snapshot reuse and retry OK")


def verify_spans(folder, source, cmd, errors):
    expected = []
    for above, group in groupby(enumerate(errors), key=lambda row: row[1] > 0.00004):
        if above:
            run = list(group)
            start = run[0][0]
            offset, peak = max(run, key=lambda row: row[1])
            expected.append(dict(input_start=str(ORIGIN+start), timeline_start=str(START+start),
                                 frames=len(run), peak=peak, peak_input_frame=str(ORIGIN+offset),
                                 peak_timeline_frame=str(START+offset)))
    require(len(expected) > 2, "Expected multiple separated runs")
    result = subprocess.run(cmd+["--max-spans", "2"], cwd=folder.parent, capture_output=True)
    cli = json.loads(result.stdout)["reconstruction"]
    require(result.returncode == 1 and cli["left"]["span_count"] == 0 and
            cli["left"]["spans"] == [] and cli["right"]["spans"] == expected[:2]
            and cli["right"]["span_count"] == len(expected)
            and cli["right"]["next_timeline_start"] == expected[2]["timeline_start"]
            and cli["right"]["over_limit"] == sum(r["frames"] for r in expected),
            "Bounded CLI span report")
    with StereoPair.open(folder) as pair, pair.open_reference(source) as ref:
        for cap in (-1, True, 4097, 1.5):
            reject(lambda: ref.measure(limit=0, max_spans=cap))
        reject(lambda: ref.measure(max_spans=2))
        cancel = Mock(side_effect=[None, InterruptedError])
        reject(lambda: ref.measure(limit=0.00004, max_spans=2, checkpoint=cancel), InterruptedError)
        for block in (4093, 65536):
            side = ref.measure(limit=0.00004, block=block, max_spans=4096)["right"]
            require(side["spans"] == expected and side["next_timeline_start"] is None,
                    "Span drift at block boundary")
        resume = int(cli["right"]["next_timeline_start"])
        tail = ref.measure(resume, START+FRAMES-resume, limit=0.00004, max_spans=4096)
        require(tail["right"]["spans"] == expected[2:], "Skipped or repeated run")
        hit = next(r for r in expected if r["frames"] >= 2)
        pos = int(hit["timeline_start"])
        clipped = ref.measure(pos, 2, limit=0.00004, block=1, max_spans=1)["right"]
        require(clipped["span_count"] == 1 and clipped["spans"][0]["frames"] == 2,
                "Split adjacent frames")
        peak = int(hit["peak_timeline_frame"])
        equal = ref.measure(peak, 1, limit=hit["peak"], max_spans=1)["right"]
        require(equal["spans"] == [] and equal["over_limit"] == 0, "Included equal threshold")
        require(pair.read(peak, 1).start == peak, "Cannot navigate to peak")
    print(folder.name, len(expected), "right spans, first two and resume exact")


def reconstruction(folder, source):
    cmd = [sys.executable, "-I", "-S", "import_modes.py", folder.name,
           "--source", str(source.resolve()), "--limit", "0.00004"]
    report = json.loads(subprocess.check_output(cmd, cwd=folder.parent))["reconstruction"]
    raw = source.read_bytes()
    require(report["input_sha256"] == hashlib.sha256(raw).hexdigest()
            and report["frames"] == FRAMES, "Wrong reconstruction source")
    with wave.open(str(source), "rb") as wav:
        dry = struct.unpack(f"<{2*FRAMES}h", wav.readframes(FRAMES))
    a, b = [struct.unpack_from(f"<{2*FRAMES}f", (folder/(role+".wav")).read_bytes(), 58)
            for role in ("harmonic", "percussive")]
    with StereoPair.open(folder) as pair:
        for value in (-1, True, math.inf, math.nan):
            reject(lambda: pair.measure_reconstruction(source, limit=value))
        for block in (0, 65537):
            reject(lambda: pair.measure_reconstruction(source, block=block))
        # Same rate and frame count, different last byte.
        other = folder.parent/"other.wav"
        other.write_bytes(raw[:-1]+bytes([raw[-1]^1]))
        reject(lambda: pair.measure_reconstruction(other))
        # Cancel after the first PCM comparison block, then retry the same pair.
        cancel = Mock(side_effect=[None]*(2+math.ceil(len(raw)/65536)) + [InterruptedError])
        reject(lambda: pair.measure_reconstruction(source, block=4093, checkpoint=cancel),
               InterruptedError)
        retry = pair.measure_reconstruction(source, block=4093)
        selections(pair, source, dry, a, b)
        for ch, side in enumerate(("left", "right")):
            errors = [abs(dry[i]/32768-(a[i]+b[i])) for i in range(ch, len(dry), 2)]
            peak = max(errors)
            offset = errors.index(peak)
            rms = math.sqrt(math.fsum(x*x for x in errors)/FRAMES)
            for row in (report[side], retry[side]):
                require(row["peak"] == peak and math.isclose(row["rms"], rms, rel_tol=1e-13)
                        and row["peak_input_frame"] == str(ORIGIN+offset)
                        and row["peak_timeline_frame"] == str(START+offset), "Clock or error drift")
            require(report[side]["over_limit"] == 0 and retry[side]["over_limit"] is None,
                    "Unexpected threshold result")
            print(pair.mode, side, "peak", peak, "RMS", rms)
        # A nonzero limit selects many left-side quantization residuals.
        limited = pair.measure_reconstruction(source, start=START+4091, frames=4097,
                                              limit=0.00001, max_spans=3)
        for ch, side in enumerate(("left", "right")):
            flags = [abs(dry[i]/32768-(a[i]+b[i])) > 0.00001
                     for i in range(2*4091+ch, 2*8188, 2)]
            runs = [len(list(g)) for above, g in groupby(flags) if above]
            row = limited[side]
            require(row["span_count"] == len(runs) and row["over_limit"] == sum(flags)
                    and [span["frames"] for span in row["spans"]] == runs[:3],
                    "Per-channel selection mismatch")
        require(limited["left"]["span_count"] > 3, "Missing left-side runs")

    # Simulate a delayed right stem with matching file metadata to isolate signal checks.
    path, manifest = folder/"percussive.wav", folder/"pair.json"
    original, saved = path.read_bytes(), manifest.read_bytes()
    shifted = list(b)
    shifted[1::2] = [b[-1], *b[1:-1:2]]
    data = original[:58] + struct.pack(f"<{2*FRAMES}f", *shifted)
    doc = json.loads(saved)
    doc["outputs"][1]["sha256"] = hashlib.sha256(data).hexdigest()
    try:
        path.write_bytes(data)
        manifest.write_text(json.dumps(doc))
        result = subprocess.run(cmd, cwd=folder.parent, capture_output=True)
        changed = json.loads(result.stdout)["reconstruction"]
        errors = [abs(dry[i]/32768-(a[i]+shifted[i])) for i in range(1, len(dry), 2)]
        count = sum(x > 0.00004 for x in errors)
        require(result.returncode == 1 and changed["left"] == report["left"]
                and changed["right"]["over_limit"] == count > 0, "Missed one-frame shift")
        for fail in (False, True):
            offset = next(i for i in range(FRAMES) if
                          (abs(dry[2*i+1]/32768-(a[2*i+1]+shifted[2*i+1])) > 0.00004) == fail)
            single = subprocess.run(cmd+["--start", str(START+offset), "--frames", "1"],
                                    cwd=folder.parent, capture_output=True)
            measured = json.loads(single.stdout)["reconstruction"]
            require(single.returncode == int(fail) and measured["right"]["over_limit"] == int(fail)
                    and measured["frames"] == 1 and measured["input_start"] == str(ORIGIN+offset),
                    "CLI counted frames outside the selection")
        print(folder.name, "shifted right frames over limit", count)
        verify_spans(folder, source, cmd, errors)
    finally:
        path.write_bytes(original)
        manifest.write_bytes(saved)


def timeline_regions(folder, source):
    # Replace a few samples in a private test copy with exact binary residuals.
    edited = folder.with_name(folder.name+"-regions")
    shutil.copytree(folder, edited)
    path = edited/"pair.json"
    doc = json.loads(path.read_bytes())
    with wave.open(str(source), "rb") as wav:
        dry = struct.unpack(f"<{2*FRAMES}h", wav.readframes(FRAMES))
    changes = {4091: (.25, 0), 4092: (.5, .25), 4093: (0, .75), 4094: (0, .75),
               4095: (.125, .125), 4096: (0, .25), 4097: (.25, 0),
               65535: (.5, .5), 65536: (.25, .5), FRAMES-1: (.25, 0)}
    for item in doc["outputs"]:
        track = edited/item["file"]
        data = bytearray(track.read_bytes())
        for frame, delta in changes.items():
            samples = (dry[2*frame]/32768, dry[2*frame+1]/32768)
            if item["role"] == "percussive":
                samples = delta
            struct.pack_into("<ff", data, 58+frame*8, *samples)
        item["peak"] = max(map(abs, struct.unpack_from(f"<{2*FRAMES}f", data, 58)))
        item["sha256"] = hashlib.sha256(data).hexdigest()
        track.write_bytes(data)
    path.write_text(json.dumps(doc))

    def span(pos, n, left, right, peak, at, side):
        return dict(input_start=str(ORIGIN+pos), timeline_start=str(START+pos), frames=n,
                    left_frames=left, right_frames=right, peak=peak, peak_side=side,
                    peak_input_frame=str(ORIGIN+at), peak_timeline_frame=str(START+at))

    expected = [span(4091, 4, 2, 3, .75, 4093, "right"),
                span(4096, 2, 1, 1, .25, 4096, "right"),
                span(65535, 2, 2, 2, .5, 65535, "both"),
                span(FRAMES-1, 1, 1, 0, .25, FRAMES-1, "left")]
    cmd = [sys.executable, "-I", "-S", "import_modes.py", edited.name,
           "--source", str(source.resolve()), "--limit", "0.125", "--max-regions", "2"]
    cli = subprocess.run(cmd, cwd=edited.parent, capture_output=True)
    result = json.loads(cli.stdout)["reconstruction"]
    page = result["timeline"]
    require(cli.returncode == 1 and page["spans"] == expected[:2] and page["span_count"] == 4
            and page["over_limit"] == 9 and page["next_timeline_start"] == str(START+65535)
            and "spans" not in result["left"], "Combined CLI truncation")
    with StereoPair.open(edited) as pair, pair.open_reference(source) as ref:
        reject(lambda: ref.measure(max_regions=1))
        for bad in (-1, 4097, True, 1.5):
            reject(lambda: ref.measure(limit=.125, max_regions=bad))
        cancel = Mock(side_effect=[None, InterruptedError])
        reject(lambda: ref.measure(block=4093, limit=.125, max_regions=4, checkpoint=cancel),
               InterruptedError)
        for block in (4093, 65536):
            both = ref.measure(block=block, limit=.125, max_spans=1, max_regions=4)
            require(both["timeline"] == dict(span_count=4, spans=expected, over_limit=9,
                                              next_timeline_start=None)
                    and len(both["left"]["spans"]) == len(both["right"]["spans"]) == 1,
                    "Timeline lost a run at a block or per-side limit")
        resume = int(page["next_timeline_start"])
        tail = ref.measure(resume, START+FRAMES-resume, limit=.125, max_regions=2)
        require(page["spans"]+tail["timeline"]["spans"] == expected, "Resume drift")
        clipped = ref.measure(START+4092, 2, block=1, limit=.125, max_regions=1)
        require(clipped["timeline"]["spans"] == [span(4092, 2, 1, 2, .75, 4093, "right")],
                "Selection edge drift")
        quiet = ref.measure(START+4095, 1, limit=.125, max_regions=1)
        require(quiet["timeline"]["span_count"] == 0, "Included equal limit")
        for item in expected:
            peak = int(item["peak_timeline_frame"])
            require(max(pair.read(peak, 1).percussive) == item["peak"], "Wrong peak navigation")
    print(folder.name, "4 combined spans, 9 distinct frames, navigation and resume OK")


def failures(folder):
    path = folder/"pair.json"
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    for changes in (dict(timeline_start=START), dict(timeline_start="01"),
                    dict(input_start=str(2**64-FRAMES)), dict(mode="unknown"),
                    dict(method_version="3"), dict(channels=["R", "L"]), dict(pre_fader=1)):
        path.write_text(json.dumps(dict(json.loads(raw), **changes)))
        reject(lambda: StereoPair.open(folder))
    path.write_text(json.dumps(dict(json.loads(raw), timeline_start="0")))
    reject(lambda: StereoPair.open(folder, expected_sha256=sha))
    path.write_bytes(b'{"frames": 7,'+raw[1:])
    reject(lambda: StereoPair.open(folder))
    for changes in (dict(role="harmonic"), dict(file="../percussive.wav"), dict(peak=-1)):
        doc = json.loads(raw)
        doc["outputs"][1].update(changes)
        path.write_text(json.dumps(doc))
        reject(lambda: StereoPair.open(folder))
    path.write_bytes(raw)
    track = folder/"percussive.wav"
    hidden = track.rename(folder/"missing")
    reject(lambda: StereoPair.open(folder))
    hidden.rename(track)
    original = track.read_bytes()
    track.write_bytes(original[:-1]+bytes([original[-1]^1]))
    reject(lambda: StereoPair.open(folder))
    for corrupted in (original[:-8], original+b"x", b"FAIL"+original[4:],
                      original[:58]+struct.pack("<f", float("nan"))+original[62:]):
        track.write_bytes(corrupted)
        doc = json.loads(raw)
        doc["outputs"][1]["sha256"] = hashlib.sha256(corrupted).hexdigest()
        path.write_text(json.dumps(doc))
        reject(lambda: StereoPair.open(folder))
    track.write_bytes(original)
    path.write_bytes(raw)
    cancel = Mock(side_effect=[None, None, None, InterruptedError])
    reject(lambda: StereoPair.open(folder, checkpoint=cancel), InterruptedError)
    with StereoPair.open(folder, expected_sha256=sha) as pair:
        require(pair.frames == FRAMES, "Retry failed")


def check(lib, root):
    src, folder = root/"input.wav", root/"set"
    fixture(src, 2)
    prepare_hpss_modes(lib, src, folder, origin=ORIGIN, block=4093)
    song = TrackSet.open(folder)
    try:
        song.move("S", START)
        for mode in ("linked", "independent"):
            export_hpss_mode(song, root/mode, mode, block=4093)
    finally:
        song.close()
    standalone = root/"isolated"
    standalone.mkdir()
    shutil.copyfile(import_modes.__file__, standalone/"import_modes.py")
    for mode in ("linked", "independent"):
        verify((root/mode).rename(standalone/mode), mode)
        reconstruction(standalone/mode, src)
        timeline_regions(standalone/mode, src)
    failures(standalone/"independent")
    print("Isolated CLI, both pairs x 70140 aligned frames, rejection, cancellation and retry OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
