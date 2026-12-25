"""Offline window parity using the existing two-voice timing test fixture."""
from base64 import b64decode
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_timed_ipa import CAST, source
from check_project_timing import project
from refresh import PreviewSession


def reference(samples, frame, rate):
    # Independent, scalar calculation at the requested destination position.
    index, remainder = divmod(frame * 24000, rate)
    if not remainder:
        return samples[index]
    weighted, weights = [], []
    for pos in range(index - 23, index + 25):
        x = math.pi * ((pos - index) - remainder / rate)
        window = .42 + .5 * math.cos(x / 24) + .08 * math.cos(x / 12)
        weight = window * math.sin(x) / x
        weights.append(weight)
        if 0 <= pos < len(samples):
            weighted.append(weight * samples[pos])
    return max(-32768, min(32767, round(math.fsum(weighted) / math.fsum(weights))))


def check(root):
    samples, report = PreviewSession().render(source(-119), CAST, timed_ipa=True)
    path = root / "take.wav"
    little = samples[:]
    if sys.byteorder == "big":
        little.byteswap()
    with wave.open(str(path), "wb") as wav:
        wav.setparams((1, 2, 24000, len(samples), "NONE", "NONE"))
        wav.writeframes(little.tobytes())

    def read(rate, start, count, reject=False, audio=True):
        cmd = ["node", Path(__file__).with_name("project_timing.mjs"), "-", str(rate),
               "--frames", str(start), str(count)]
        if audio:
            cmd.extend(["--wav", path])
        result = subprocess.run(cmd, input=json.dumps(report).encode(), capture_output=True)
        if reject:
            assert result.returncode and not result.stdout and b"AssertionError" in result.stderr
            return
        assert not result.returncode, result.stderr
        out = json.loads(result.stdout)
        window = out["window"]
        assert (window["startFrame"], window["frameCount"]) == (start, count)
        expected = []
        for row in out["timedIpa"]:
            for p in row["phonemes"]:
                a, b = max(start, p["startFrame"]), min(start+count, p["endFrame"])
                if b > a:
                    expected.append(dict(track=row["track"], note=row["note"], id=p["id"],
                                         offset=a-start, phonemeOffset=a-p["startFrame"], frameCount=b-a))
        assert window["spans"] == expected
        if not audio:
            assert "pcm16leBase64" not in window
            return window
        assert window["sourcePcm16leSha256"] == report["pcm16leSha256"]
        pcm = b64decode(window["pcm16leBase64"], validate=True)
        assert len(pcm) == 2*count
        return pcm

    for rate in (24000, 44100, 48000, 96000):
        full = project(report, rate)
        lead, lower = full["timedIpa"]
        length = full["frames"]
        start, vowel, end = lead["startFrame"], lead["vowelFrame"], lead["endFrame"]
        split = lead["pitchCurve"]["points"][1]["frame"]
        assert lower["startFrame"] == vowel
        whole = read(rate, 0, length)
        if rate == 24000:
            assert whole == little.tobytes()
        cuts = [0, start, start+47, vowel, vowel+1, split-1, split+1, end, length-1, length]
        pieces = [read(rate, a, b-a) for a, b in zip(cuts, cuts[1:])]
        assert b"".join(pieces) == whole
        assert read(rate, split-127, 257) == whole[2*(split-127):2*(split+130)]
        for center in (start, vowel, split, end):
            for f in range(center-12, center+13):
                value = int.from_bytes(whole[2*f:2*f+2], "little", signed=True)
                assert abs(value - reference(samples, f, rate)) <= 1
        print(rate, length, "9 pieces, seek and 100 scalar checks")
    assert read(44100, 19331, 17, audio=False)["spans"][0]["phonemeOffset"] == 14
    for start, count in ((-1, 1), (0, 0), (report["frames"]-1, 2)):
        read(24000, start, count, reject=True)
    payload = bytearray(path.read_bytes())
    payload[44+2*11000] ^= 1
    path.write_bytes(payload)
    read(48000, 0, 1, reject=True)
    payload[44+2*11000] ^= 1
    payload[22] = 2
    path.write_bytes(payload)
    read(48000, 0, 1, reject=True)
    print("PASS 36 adjacent windows, 4 seeks, 400 samples, 5 rejections")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp))
