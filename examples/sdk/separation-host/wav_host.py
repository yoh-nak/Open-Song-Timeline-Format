"""Stream a PCM16 WAV through the installed separation ABI into a new track folder."""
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

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/source-separation/examples"))
from result import Info, PitchSpan, Read, Result, Write, pitch_args

CHUNK = 65536


def revision(path):
    st = path.stat()
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns


def uninterrupted():
    """Default checkpoint for synchronous callers."""


def digest(path, copy=None, *, checkpoint=uninterrupted):
    sha = hashlib.sha256()
    checkpoint()
    with path.open("rb") as src:
        while data := src.read(CHUNK):
            sha.update(data)
            if copy is not None and copy.write(data) != len(data):
                raise OSError("Short snapshot write")
            checkpoint()
    return sha.hexdigest()


def render(lib, src, raw, origin, guide, block, progress):
    channels, width, rate, frames = src.getparams()[:4]
    if (channels not in (1, 2) or width != 2 or not rate or not frames or
            frames * channels * 2 > 0xffffffff - 36):
        raise ValueError("Expected nonempty mono or stereo PCM16 WAV within RIFF limits")
    if not 0 <= origin <= 2**64 - 1 - frames or not 1 <= block <= 65536:
        raise ValueError("Invalid frame range or block size")
    if guide is None:
        family, method = b"harmonic-percussive", b"hpss"
        roles = ["harmonic", "percussive"]
        run = lib.ostf_separation_run_v1
        prefix, request = [c.c_char_p, c.c_char_p], (family, method)
    else:
        family, method = b"pitch-guided", b"pitch-comb"
        roles = ["pitched-target", "residual"]
        run = lib.ostf_separation_run_pitch_v1
        prefix = [c.POINTER(PitchSpan), c.c_size_t]
        request = (pitch_args(guide, frames), len(guide))
    query = lib.ostf_separation_query_v1
    query.argtypes, query.restype = [c.c_char_p, c.c_size_t], c.POINTER(Info)
    selected = query(family, 0)
    if not selected or selected.contents.method != method or selected.contents.output_count != 2:
        raise ValueError("Requested separation unavailable")
    run.argtypes = prefix + [c.c_uint64, c.c_uint64, c.c_uint, c.c_uint, c.c_size_t,
                             c.c_void_p, Read, Write, c.c_void_p, c.POINTER(Result)]
    run.restype = c.c_int
    errors = []
    staged = 0
    peak = 0.0

    @Read
    def read(_, start, count, dst):
        try:
            if start + count > frames:
                raise ValueError("Input read outside clip")
            src.setpos(start)
            pcm = array.array("h", src.readframes(count))
            if len(pcm) != count * channels:
                raise ValueError("Truncated WAV")
            if sys.byteorder != "little":
                pcm.byteswap()
            for i, x in enumerate(pcm):
                dst[i] = x / 32768
            return count
        except BaseException as exc:
            errors.append(exc)
            return 0

    @Write
    def stage(_, start, count, buffers, outputs):
        nonlocal staged, peak
        try:
            if outputs != 2 or start != staged or not 0 < count <= min(block, frames-start):
                raise ValueError("Invalid output block")
            for i, track in enumerate(raw):
                samples = array.array("f", c.string_at(buffers[i], count * channels * 4))
                peak = max(peak, max(map(abs, samples)))
                samples.tofile(track)
            staged += count
            if progress and progress(staged, frames):
                raise InterruptedError("Separation cancelled")
            return 0
        except BaseException as exc:
            errors.append(exc)
            return 1

    result = Result()
    code = run(*request, origin, frames, channels, rate, block, None,
               read, stage, None, c.byref(result))
    if errors:
        raise errors[0]
    if (code or result.status or not result.info or result.input_start != origin or
            result.input_frames != frames or result.accepted_frames != frames or
            staged != frames or result.channels != channels or result.sample_rate_hz != rate):
        raise RuntimeError(f"Incomplete separation, status {code}")
    info = result.info.contents
    if (info.capability != family or info.method != method or info.frame_mapping != b"identity"
            or info.output_count != 2 or [info.roles[i].decode() for i in range(2)] != roles):
        raise ValueError("Unexpected separation metadata")
    meta = {k: v.decode() if v else None for k, kind in Info._fields_ if kind == c.c_char_p
            for v in [getattr(info, k)]}
    meta.update({k: getattr(result, k) for k, _ in Result._fields_ if k != "info"})
    if guide is not None:
        meta["guide"] = guide
    scale = 32767 / peak if peak > 32767 / 32768 else 32768
    meta.update(format="separation-result/1", pcm16_scale=scale, outputs=[])
    return meta, roles


def encode(track, path, meta, *, checkpoint=uninterrupted):
    channels = meta["channels"]
    remaining = meta["input_frames"] * channels
    if track.tell() != remaining * 4:
        raise OSError("Incomplete float track")
    track.seek(0)
    with wave.open(str(path), "wb") as out:
        out.setparams((channels, 2, meta["sample_rate_hz"], meta["input_frames"], "NONE", ""))
        while remaining:
            checkpoint()
            samples = array.array("f")
            samples.fromfile(track, min(remaining, CHUNK))
            pcm = array.array("h", (round(x * meta["pcm16_scale"]) for x in samples))
            if sys.byteorder != "little":
                pcm.byteswap()
            out.writeframesraw(pcm.tobytes())
            remaining -= len(samples)


def export(lib, source, output, *, origin=0, guide_path=None, block=65521, progress=None,
           checkpoint=uninterrupted):
    if os.path.lexists(output):
        raise FileExistsError(output)
    inputs = [source] if guide_path is None else [source, guide_path]
    revisions = [revision(p) for p in inputs]
    guide = None
    if guide_path is not None:
        guide_bytes = guide_path.read_bytes()
        guide = json.loads(guide_bytes)
        if not isinstance(guide, list):
            raise ValueError("Expected pitch spans")
    # All temporary files share the destination volume. Only the finished
    # subdirectory is moved, after all files have closed successfully.
    with tempfile.TemporaryDirectory(dir=output.parent, prefix=".separate-") as folder:
        temp = Path(folder)
        stage = temp / "tracks"
        stage.mkdir()
        with (temp / "snapshot").open("w+b") as snapshot, (temp / "a").open("w+b") as a, \
                (temp / "b").open("w+b") as b:
            sha = digest(source, snapshot, checkpoint=checkpoint)
            snapshot.seek(0)
            with wave.open(snapshot, "rb") as src:
                meta, roles = render(lib, src, (a, b), origin, guide, block, progress)
            for role, track in zip(roles, (a, b)):
                path = stage / (role + ".wav")
                encode(track, path, meta, checkpoint=checkpoint)
                meta["outputs"].append(dict(role=role, file=path.name, sha256=digest(path, checkpoint=checkpoint),
                                            frames=meta["input_frames"], input_start=origin))
        meta["input_sha256"] = sha
        (stage / "result.json").write_text(json.dumps(meta, indent=2, allow_nan=False) + "\n",
                                            encoding="utf8")
        if (digest(source, checkpoint=checkpoint) != sha or (guide_path is not None and guide_path.read_bytes() != guide_bytes)
                or revisions != [revision(p) for p in inputs]):
            raise RuntimeError("Source or guide changed during separation")
        if os.path.lexists(output):
            raise FileExistsError(output)
        stage.rename(output)
    return meta


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--origin", type=int, default=0)
    parser.add_argument("--guide", type=Path)
    parser.add_argument("--block", type=int, default=65521)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    export(c.CDLL(str(args.library.resolve())), args.source, args.output,
           origin=args.origin, guide_path=args.guide, block=args.block)
