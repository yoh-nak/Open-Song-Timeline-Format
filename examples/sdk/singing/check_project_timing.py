"""Compare independent host projections with exact times and 48 kHz requests."""
from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import subprocess

from check_timed_ipa import CAST, source
from ostf_sdk._offline_singing import _requests
from refresh import PreviewSession


def project(report, rate, reject=False):
    script = Path(__file__).with_name("project_timing.mjs")
    result = subprocess.run(["node", script, "-", str(rate)], input=json.dumps(report).encode(),
                            capture_output=True)
    if reject:
        assert result.returncode and not result.stdout and b"AssertionError" in result.stderr
        return
    assert not result.returncode, result.stderr
    return json.loads(result.stdout)


def check():
    session = PreviewSession()
    for offset, bpm in [(-119, 120), (-117, 120), (-119, 123.456)]:
        doc = json.loads(source(offset))
        doc["timeline"]["tempoChanges"][0]["bpm"] = bpm
        raw = json.dumps(doc).encode()
        _, report = session.render(raw, CAST, timed_ipa=True)
        requests = _requests(raw)
        ticks = [960 + offset, 960, 1440, 1920, 7680]
        # Integrate the three known tempo spans without the SDK or JS clock.
        def seconds(t):
            return (min(t, 900) / Fraction(str(bpm)) +
                    Fraction(max(0, min(t, 1440)-900), 80) +
                    Fraction(max(0, t-1440), 60)) / 16
        assert report["scoreClock"] == dict(ppq=960, duration=7680,
                                             tempoChanges=doc["timeline"]["tempoChanges"])
        for rate in (24000, 44100, 48000, 96000):
            output = project(report, rate)
            assert output["rate"] == rate and output["sourceSha256"] == report["sourceSha256"]
            assert not {"windows", "voiceWindows", "renderedFrames"} & output.keys()
            pickup, vowel, split, end, length = [round(seconds(t)*rate) for t in ticks]
            assert output["frames"] == length
            if rate == 24000:
                assert output["timedIpa"] == report["timedIpa"]
            if rate == 48000 and bpm == 120:
                assert pickup - 2 * report["timedIpa"][0]["startFrame"] == (1 if offset == -119 else -1)
            for row, request in zip(output["timedIpa"], requests, strict=True):
                start = pickup if row["track"] == "lead" else vowel
                assert (row["startFrame"], row["vowelFrame"], row["endFrame"],
                        row["noteEndFrame"]) == (start, vowel, end, end)
                points = row["pitchCurve"]["points"]
                assert [p["frame"] for p in points] == ([vowel, split, end] if start == pickup else [vowel, split])
                for p, original in zip(row["phonemes"], request["phonemes"], strict=True):
                    assert p["id"] == original["id"]
                    assert p["startFrame"] == (pickup if p["symbol"] == "s" else vowel)
                    assert p["endFrame"] == (vowel if p["symbol"] == "s" else end)
                    if rate == 48000:
                        assert (p["startFrame"], p["endFrame"]) == (original["startFrame"], original["endFrame"])
                if rate == 48000:
                    assert [p["frame"] for p in points] == [p["frame"] for p in request["pitchCurves"][0]["points"]]
            print(bpm, offset, rate, pickup, vowel, split, end, length)
    for field in ("phonemes", "pitchCurve", "noteEndFrame"):
        bad = deepcopy(report)
        row = bad["timedIpa"][0]
        if field == "phonemes":
            row[field][0]["startTick"] += 1
        elif field == "pitchCurve":
            row[field]["points"][1]["frame"] += 1
        else:
            row[field] -= 1
        project(bad, 48000, reject=True)
    project(report, 32000, reject=True)
    print("PASS 12 projections, 4 rejections")


if __name__ == "__main__":
    check()
