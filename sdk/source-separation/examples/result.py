"""Save a complete separation and its versioned result in a new directory."""
# SPDX-License-Identifier: MIT
import argparse
import array
import cmath
import math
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


def refine_guide(data, channels, rate, guide, *, harmonics=False):
    """Estimate one shared frequency per sustained note without moving its edges."""
    spans = pitch_args(guide, len(data) // channels)
    refined = []
    end = 0
    for note, span in zip(guide, spans):
        hz = span.frequency_hz
        if span.start_frame < end or span.frames < math.ceil(6 * (rate / hz)):
            raise ValueError("Overlapping or short pitch span")
        end = span.start_frame + span.frames
        hop = round(8 * rate / hz)
        if harmonics:
            from partials import harmonic_frequency
            hz = harmonic_frequency(data, channels, rate, span.start_frame, span.frames, hz)
        elif span.frames >= 5 * hop:
            start = span.start_frame + (span.frames - 5 * hop) // 2
            candidate = steady_frequency(data, channels, rate, start, hop, hz)
            if candidate != hz and coherent_tone(data, channels, rate, span, hop, candidate):
                hz = candidate
        refined.append(dict(note, frequency_hz=hz))
    return refined


def coherent_tone(data, channels, rate, span, hop, hz):
    """Reject beating or drift that can resemble steady detuning near the center."""
    # A single steady partial has a constant complex amplitude after demodulation.
    # Probe up to half a second, never crossing the note or using absolute time
    # for phase. Compare channels separately to preserve opposite polarities.
    width = 2 * hop
    extent = min(span.frames - width, rate // 2)
    start = span.start_frame + (span.frames - width - extent) // 2
    omega = math.tau * hz / rate
    kernel = [math.sin(math.pi * i / width)**2 * cmath.exp(-1j * omega * i)
              for i in range(width)]
    count = 9
    observations = []
    total = [0j] * channels
    power = 0
    for k in range(count):
        offset = k * extent // (count - 1)
        at = (start + offset) * channels
        phase = cmath.exp(-1j * omega * offset)
        row = []
        for ch in range(channels):
            samples = data[at+ch:at+ch+width*channels:channels]
            value = phase * sum(x * z for x, z in zip(samples, kernel))
            row.append(value)
            total[ch] += value
            power += abs(value)**2
        observations.append(row)
    if not power:
        return False
    if sum(abs(z)**2 for z in total) >= 0.98 * count * power:
        return True

    # A decaying partial keeps its phase while its amplitude falls. Fit a
    # shared exponential envelope in the candidate band, never to broadband
    # PCM. Check complex values, so a phase turn cannot masquerade as decay.
    first = observations[0]
    initial = sum(abs(z)**2 for z in first)
    final = sum(abs(z)**2 for z in observations[-1])
    if not initial or not 0.25**2 * initial <= final < initial:
        return False
    ratio = math.sqrt(final / initial)
    for k, row in enumerate(observations[1:], 1):
        gain = ratio ** ((k * extent // (count - 1)) / extent)
        error = sum(abs(z - gain * ref)**2 for z, ref in zip(row, first))
        if error > 0.04**2 * initial * gain**2:
            return False
    return True


def steady_frequency(data, channels, rate, start, hop, hz):
    # Measure phase drift against the guide in four overlapping Hann windows.
    # Sum channel cross-products, so opposite stereo polarities cannot cancel.
    omega = math.tau * hz / rate
    window = [math.sin(math.pi * i / (2 * hop)) ** 2 for i in range(2 * hop)]
    kernel = [w * cmath.exp(-1j * omega * i) for i, w in enumerate(window)]
    estimates = []
    for k in range(4):
        at = (start + k * hop) * channels
        values = []
        energy = 0
        for ch in range(channels):
            samples = data[at+ch:at+ch+2*hop*channels:channels]
            values.append(sum(x * z for x, z in zip(samples, kernel)))
            energy += sum(w * x * x for x, w in zip(samples, window))
        # A weak fundamental or an isolated impulse is insufficient evidence.
        if not energy or 2 * sum(abs(z)**2 for z in values) < 0.35 * hop * energy:
            return hz
        if k:
            cross = sum(a.conjugate() * z for a, z in zip(previous, values))
            if not cross:
                return hz
            drift = cmath.phase(cross * cmath.exp(-1j * omega * hop))
            estimates.append(hz + drift * rate / (math.tau * hop))
        previous = values
    if 1200 * math.log2(max(estimates) / min(estimates)) > 4:
        return hz
    cents = 1200 * math.log2(sum(estimates) / (3 * hz))
    if not 1 <= abs(cents) <= 51:
        return hz
    return min(1600, max(50, hz * 2**(max(-50, min(50, cents)) / 1200)))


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
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--refine-harmonics", action="store_true", help="adjust notes using agreeing upper harmonics")
    modes.add_argument("--refine-guide", action="store_true", help="adjust steady pitches by up to 50 cents")
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    library = c.CDLL(str(args.library.resolve()))
    audio = load(args.wav) if args.wav else demo()
    guide = json.loads(args.guide.read_text(encoding="utf8")) if args.guide else None
    if args.guide and guide is None:
        parser.error("Expected pitch spans, not null")
    refine = args.refine_guide or args.refine_harmonics
    if refine and guide is None:
        parser.error("pitch refinement requires --guide")
    effective = refine_guide(*audio, guide, harmonics=args.refine_harmonics) if refine else guide
    metadata, signals = process(library, *audio, args.origin, effective)
    if refine:
        method = "partial-consensus/3" if args.refine_harmonics else "steady-phase/3"
        metadata.update(requested_guide=guide, guide_refinement=method)
    save(args.output, metadata, signals)
