"""Compare linked /s/ pickup clocks on both sides of the old 80 ms gate."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cast_worker
from check_bound_singer import cast, previous
from check_stop_ending import suffix
from continuous import render, PROFILES
from xsampa_host import render as bounce


def probe(job, singer, caps, length):
    # Direct engine probe on the frame grid. Preserve 50 ms of voiced context.
    req = deepcopy(job)
    req["capabilities"] = caps
    left, hiss, vowel = req["phonemes"][2:5]
    edge = vowel["startFrame"]
    left["startFrame"] = edge-7200
    left["endFrame"] = hiss["startFrame"] = edge-length
    vowel["endFrame"] = edge+4800
    req["phonemes"] = [left, hiss, vowel]
    req["pcm"].update(startFrame=edge-7200, frameCount=12000)
    def run(part):
        answer = render(part, caps, PROFILES[singer])
        return base64.b64decode(answer["audio"]), answer["checkpoints"]
    pcm, points = run(req)
    if length in (48, 1919, 1920, 3839, 3840):
        for index in (1, 2):
            offset = points[index]["frame"]-req["pcm"]["startFrame"]
            assert run(suffix(req, points[index], index)) == (pcm[2*offset:], points[index:])
    return struct.unpack("<4800h", pcm[14400:24000])


def rms(samples):
    return math.sqrt(sum(x*x for x in samples)/len(samples))


def check(root):
    raw = (HERE/"mixed.ostf").read_bytes()
    for singer in ("extended", "compact-wide"):
        opts = cast(singer)
        opts["default"].append("--smooth-pickup-s")
        reports, audit = bounce(raw, root/singer, start_frame=12000, **opts)
        assert reports, audit
        job, _, _ = previous(root/singer, 0)
        smooth = job["capabilities"]
        cmd = opts["default"][:-1]+["--anchor-pickup-s"]
        old = json.loads(subprocess.check_output(cmd, input=json.dumps(
            dict(operation="capabilities", protocol=job["protocol"])).encode()))
        assert old["engineId"] != smooth["engineId"] and smooth["smoothPickupS"]
        lengths = [48, 240, 480, 960, 1440, 1919, 1920, 1921, 3839, 3840, 3841, 4500]
        samples = {n:probe(job, singer, smooth, n) for n in lengths}
        reference = probe(job, singer, old, 3840)
        before = probe(job, singer, old, 3839)
        assert before != reference
        assert all(samples[n] == reference for n in lengths if n >= 1920)
        assert max(abs(x-y) for x,y in zip(samples[1919],reference)) <= 1
        assert samples[48] != reference
        assert all(0 < rms(x[:480]) and max(map(abs,x)) < 32767 for x in samples.values())
        print(singer, "old 3839/3840 delta RMS", round(rms([x-y for x,y in zip(before,reference)]),3),
              "smooth 0, exact restart, 40 ms max delta",
              max(abs(x-y) for x,y in zip(samples[1919],reference)), flush=True)


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        check(Path(folder))
