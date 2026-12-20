# SPDX-License-Identifier: MIT
"""Cross-check the independent Node engine. Python owns analysis, never the Node render."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import wave

from pitch_session import _session


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, data):
    path.write_bytes(json.dumps(data, separators=(",", ":")).encode())


def compare(node, folder, native=None):
    engine = Path(__file__).with_name("pitch_render.cjs").resolve()
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        src, analysis, curve, receipt, dest = [work / name for name in
                                              ("take.wav", "a.json", "c.json", "r.json", "new.wav")]
        for name, file in (("source.wav", src), ("analysis.json", analysis)):
            shutil.copyfile(folder / name, file)

        def call(error=None, *, fresh=False):
            args = [node, engine, *(["--native", native] if native else []), "render" if fresh else "reopen", src, analysis, curve, dest]
            if not fresh:
                args.append(receipt)
            proc = subprocess.run(args, cwd=work, capture_output=True, text=True)
            if error:
                check(proc.returncode == 2 and json.loads(proc.stderr)["error"] == error, str(proc))
                if error != "EEXIST":
                    check(not dest.exists(), "failed call published output")
            else:
                check(proc.returncode == 0, proc.stderr)
                return json.loads(proc.stdout)

        for variant in ("up", "down", "ramp"):
            shutil.copyfile(folder / (variant + ".curve.json"), curve)
            shutil.copyfile(folder / (variant + ".receipt.json"), receipt)
            observed = call()
            check(observed == json.loads(receipt.read_bytes()), "receipt mismatch")
            check(dest.read_bytes() == (folder / (variant + ".wav")).read_bytes(), "WAV mismatch")
            dest.unlink()

        for path, suffix, error in ((src, b"", "stale-analysis"), (analysis, b" ", "stale-curve"),
                                    (curve, b" ", "receipt-mismatch")):
            original = path.read_bytes()
            path.write_bytes(original + suffix if suffix else original[:-1] + bytes([original[-1] ^ 1]))
            call(error)
            path.write_bytes(original)
        prior = json.loads(receipt.read_bytes())
        for key, wrong in (("latencyFrames", 1), ("outputFrames", 1), ("spans", []),
                           ("selectionSha256", "0"*64), ("wavSha256", "0"*64)):
            save(receipt, {**prior, key: wrong})
            call("receipt-mismatch")
        a, b = prior["startFrame"], prior["endFrameExclusive"]
        obj = json.loads(curve.read_bytes())
        for points in ([[a, 0], [b, 601]], [[a, 0], [a, 100], [b, 0]], [[a+1, 0], [b, 0]]):
            save(curve, {**obj, "points": points})
            call("invalid-curve", fresh=True)
        save(curve, {**obj, "points": [[a, 0.0], [b, 200]]})
        call("integer-required", fresh=True)
        curve.write_bytes(b'{"points":[],"points":[]}')
        call("duplicate-key", fresh=True)
        original_analysis = analysis.read_bytes()
        for key in ("regions", "windows"):
            changed = json.loads(original_analysis)
            if key == "regions":
                changed[key][0][2] = "overlap"
            else:
                changed[key][0]["startFrame"] += 1
            save(analysis, changed)
            save(curve, {**obj, "analysisSha256": sha(analysis)})
            call("unsupported-source" if key == "regions" else "invalid-window", fresh=True)
        analysis.write_bytes(original_analysis)
        save(curve, {**obj, "points": [[a, -600], [a+(b-a)//3, 0], [b, 600]]})
        # Create a previously unseen edit in Node. Python renders independently.
        node_result = call(fresh=True)
        reference = work / "reference.wav"
        python_result = _session(src, analysis, curve=curve, destination=reference)
        check(python_result == node_result and reference.read_bytes() == dest.read_bytes(), "reverse mismatch")
        call("EEXIST", fresh=True)
        check(sha(dest) == node_result["wavSha256"], "output overwritten")
        print("3 reopens, 1 reverse render, 16 refusals passed")


def dropout(node, native=None):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        source, analysis = folder / "source.wav", folder / "analysis.json"
        samples = [0 if 4600 <= i < 8300 else round(13000 * math.sin(math.tau * 330 * i / 48000))
                   for i in range(14401)]
        with wave.open(str(source), "wb") as wav:
            wav.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            wav.writeframes(struct.pack("<14401h", *samples))
        info = _session(source, analysis, regions=[[0, len(samples), "mono"]])
        check([s[2] for s in info["spans"]] == ["voiced", "undetected", "voiced"], "dropout missing")
        for variant, cents in (("up", 600), ("down", -600), ("ramp", 0)):
            curve = folder / (variant + ".curve.json")
            save(curve, dict(format="pitch-curve-v1", analysisSha256=sha(analysis),
                             points=[[0, cents], [len(samples), cents if cents else 100]]))
            dest = folder / (variant + ".wav")
            receipt = _session(source, analysis, curve=curve, destination=dest)
            save(folder / (variant + ".receipt.json"), receipt)
            _, (a, b, _), _ = info["spans"]
            check(source.read_bytes()[44+2*a:44+2*b] == dest.read_bytes()[44+2*a:44+2*b], "wet gap")
        compare(node, folder, native)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sessions", nargs="*", type=Path)
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=lambda value: Path(value).resolve())
    args = parser.parse_args()
    dropout(args.node, args.native)
    for session in args.sessions:
        compare(args.node, session, args.native)
