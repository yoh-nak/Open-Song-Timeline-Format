# SPDX-License-Identifier: MIT
"""Rebuild a pitch-analysis-v1 selection from a trusted earlier analysis and original WAV."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import struct
import sys
import tempfile
import wave

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk/portable-dsp/examples/c-api"))
from pcm16_wav import _open_pcm_wav
from pitch_session import _document, _json, _positions, _require, _runs, _sha, _validate_regions
from portable_dsp_analysis import analyze_pcm_window


def reselect(source, previous, trusted, regions):
    _require(_sha(previous) == trusted, "untrusted-analysis")
    old = _json(previous)
    _require(isinstance(old, dict) and set(old) == {"format", "source", "regions", "windows"}
             and old["format"] == "pitch-analysis-v1" and isinstance(old["windows"], list),
             "invalid-analysis")
    with tempfile.TemporaryDirectory() as folder:
        snapshot = Path(folder) / "input.wav"
        digest = hashlib.sha256()
        with open(source, "rb") as src, snapshot.open("xb") as out:
            while block := src.read(65536):
                digest.update(block)
                out.write(block)
        with _open_pcm_wav(snapshot, (2,)) as (wav, _, channels, rate):
            _require(channels == 1 and 16000 <= rate <= 48000, "unsupported-wav")
            total = wav.getnframes()
            identity = dict(sha256=digest.hexdigest(), sampleRateHz=rate, frames=total)
            _require(identity == old["source"], "stale-source")
            _validate_regions(old["regions"], rate, total)
            _validate_regions(regions, rate, total)
            # Check every prior window, including ones outside the new selection.
            list(_runs(old))
            cache = {(w["startFrame"], w["endFrameExclusive"]): w for w in old["windows"]}
            windows = []
            reused = 0
            for a, b, kind in regions:
                if kind == "unvoiced":
                    continue
                for i, j in _positions(a, b, rate):
                    if (i, j) in cache:
                        windows.append(cache[i, j])
                        reused += 1
                    else:
                        wav.setpos(i)
                        samples = struct.unpack(f"<{j-i}h", wav.readframes(j-i))
                        windows.append(analyze_pcm_window([v/32768 for v in samples],
                                                          sample_rate_hz=rate, start_frame=i))
    current = dict(format="pitch-analysis-v1", source=identity, regions=regions, windows=windows)
    data = (json.dumps(current, indent=2, allow_nan=False) + "\n").encode()
    _require(len(data) <= 1048576, "document-too-large")
    return data, dict(analysisSha256=_sha(data), reused=reused, measured=len(windows)-reused,
                      spans=[list(r[:3]) for r in _runs(current)])


def publish(target, data):
    # No partial output or overwrite, including if target names an input.
    with tempfile.TemporaryDirectory(dir=target.parent) as folder:
        staged = Path(folder) / "analysis.json"
        staged.write_bytes(data)
        os.link(staged, target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("previous", type=Path)
    parser.add_argument("trusted", help="analysisSha256 from the earlier trusted receipt")
    parser.add_argument("regions", help='JSON [[start,end,"mono"|"unvoiced"],...]')
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    try:
        data, receipt = reselect(args.source, _document(args.previous), args.trusted, _json(args.regions))
        publish(args.target, data)
        print(json.dumps(receipt))
    except (ValueError, TypeError, KeyError, OSError, EOFError, struct.error, wave.Error, RecursionError) as exc:
        parser.exit(2, f"pitch reselect: {exc}\n")
