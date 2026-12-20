"""Save a complete separation and its versioned result in a new directory."""
# SPDX-License-Identifier: MIT
import argparse
import array
import ctypes as c
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import wave

from separate import demo, load


class Info(c.Structure):
    _fields_ = [(key, c.c_char_p) for key in (
        "capability", "method", "method_version", "model", "model_version",
        "model_license", "code_license", "runtime", "build_os", "build_arch",
        "verified_platform", "frame_mapping",
    )] + [("output_count", c.c_size_t), ("roles", c.POINTER(c.c_char_p))]


class Result(c.Structure):
    _fields_ = [("info", c.POINTER(Info)), ("status", c.c_int),
                ("input_start", c.c_uint64), ("input_frames", c.c_uint64),
                ("accepted_frames", c.c_uint64), ("channels", c.c_uint),
                ("sample_rate_hz", c.c_uint)]


Sample = c.POINTER(c.c_float)
Read = c.CFUNCTYPE(c.c_size_t, c.c_void_p, c.c_uint64, c.c_size_t, Sample)
Write = c.CFUNCTYPE(c.c_int, c.c_void_p, c.c_uint64, c.c_size_t, c.POINTER(Sample), c.c_size_t)


class PitchSpan(c.Structure):
    _fields_ = [("start_frame", c.c_uint64), ("frames", c.c_uint64), ("frequency_hz", c.c_double)]


def pitch_args(guide, frames):
    if not isinstance(guide, list) or not guide:
        raise ValueError("Expected a nonempty pitch guide")
    spans = (PitchSpan * len(guide))()
    for i, note in enumerate(guide):
        if not isinstance(note, dict) or set(note) != {"start_frame", "frames", "frequency_hz"}:
            raise ValueError("Invalid pitch span fields")
        start, length, hz = note["start_frame"], note["frames"], note["frequency_hz"]
        if (type(start) is not int or type(length) is not int or start < 0 or length <= 0
                or start + length > frames or type(hz) not in (int, float) or not 50 <= hz <= 1600):
            raise ValueError("Invalid pitch span")
        spans[i] = PitchSpan(start, length, hz)
    return spans


def process(lib, data, channels, rate, origin, guide=None):
    frames = len(data) // channels
    if not 0 <= origin <= 2**64 - 1 - frames:
        raise ValueError("Invalid input frame range")
    query = lib.ostf_separation_query_v1
    query.argtypes = [c.c_char_p, c.c_size_t]
    query.restype = c.POINTER(Info)
    family = b"pitch-guided" if guide is not None else b"harmonic-percussive"
    selected = query(family, 0)
    method = b"pitch-comb" if guide is not None else b"hpss"
    if not selected or selected.contents.method != method:
        raise ValueError(f"{method.decode()} unavailable")
    if guide is None:
        run = lib.ostf_separation_run_v1
        prefix = [c.c_char_p, c.c_char_p]
        request = (family, method)
        roles_expected = ["harmonic", "percussive"]
    else:
        run = lib.ostf_separation_run_pitch_v1
        prefix = [c.POINTER(PitchSpan), c.c_size_t]
        request = (pitch_args(guide, frames), len(guide))
        roles_expected = ["pitched-target", "residual"]
    run.argtypes = prefix + [c.c_uint64, c.c_uint64, c.c_uint,
                    c.c_uint, c.c_size_t, c.c_void_p, Read, Write, c.c_void_p, c.POINTER(Result)]
    run.restype = c.c_int
    signals = [array.array("f") for _ in range(selected.contents.output_count)]
    errors = []

    @Read
    def read_pcm(_, start, count, dst):
        try:
            for i in range(count * channels):
                dst[i] = data[start * channels + i] / 32768
            return count
        except BaseException as error:
            errors.append(error)
            return 0

    @Write
    def stage(_, start, count, buffers, roles):
        try:
            if roles != len(signals) or any(len(s) != start * channels for s in signals):
                return 1
            for index, signal in enumerate(signals):
                signal.extend(buffers[index][:count * channels])
            return 0
        except BaseException as error:
            errors.append(error)
            return 1

    result = Result()
    status = run(*request, origin, frames, channels, rate, 65521, None,
                 read_pcm, stage, None, c.byref(result))
    if errors:
        raise errors[0]
    if status or result.status or result.accepted_frames != frames:
        raise RuntimeError(f"Discarded {result.accepted_frames} frames, status {status}")
    if any(len(signal) != len(data) for signal in signals):
        raise RuntimeError("Incomplete output")
    info = result.info.contents
    metadata = {key: value.decode() if value else None
                for key, kind in Info._fields_ if kind == c.c_char_p
                for value in [getattr(info, key)]}
    metadata.update({key: getattr(result, key) for key, _ in Result._fields_ if key != "info"})
    roles = [info.roles[i].decode() for i in range(info.output_count)]
    if guide is not None:
        metadata["guide"] = guide
    if roles != roles_expected:
        raise ValueError("Unexpected output roles")
    return metadata, dict(zip(roles, signals))


def save(output, metadata, signals):
    if output.exists():
        raise FileExistsError(output)
    peak = max(max(map(abs, signal)) for signal in signals.values())
    scale = 32767 / peak if peak > 32767 / 32768 else 32768
    metadata.update(format="separation-result/1", pcm16_scale=scale, outputs=[])
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / "result"
        stage.mkdir()
        for role, signal in signals.items():
            path = stage / (role + ".wav")
            samples = array.array("h", (round(s * scale) for s in signal))
            if sys.byteorder != "little":
                samples.byteswap()
            with wave.open(str(path), "wb") as dest:
                dest.setparams((metadata["channels"], 2, metadata["sample_rate_hz"], 0, "NONE", ""))
                dest.writeframes(samples.tobytes())
            metadata["outputs"].append(dict(role=role, file=path.name,
                frames=len(samples) // metadata["channels"], input_start=metadata["input_start"],
                sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        (stage / "result.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf8")
        stage.rename(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("wav", type=Path, nargs="?")
    parser.add_argument("--origin", type=int, default=0, help="placement of the first input frame")
    parser.add_argument("--guide", type=Path, help="JSON pitch spans relative to the input")
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    library = c.CDLL(str(args.library.resolve()))
    audio = load(args.wav) if args.wav else demo()
    guide = json.loads(args.guide.read_text(encoding="utf8")) if args.guide else None
    if args.guide and guide is None:
        parser.error("Expected pitch spans, not null")
    save(args.output, *process(library, *audio, args.origin, guide))
