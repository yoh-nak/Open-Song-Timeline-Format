"""Measure the last two 5 ms windows before a 25 ms rest across two singers."""
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_gap_vowels import source, render, levels, rms, samples

CASES = [(key, v) for key in (55, 67, 69, 72, 74, 76) for v in "aiɯeou"]
SINGERS = ("extended", "compact-wide")


def trial(root, mode):
    for singer in SINGERS:
        rows = []
        for group in (0, 1):
            cases = CASES[group*18:(group+1)*18]
            raw = source(cases)
            folder = root/singer/str(group)
            folder.mkdir(parents=True, exist_ok=True)
            flags = ["--gap-vowel-balance"]
            if mode == "after":
                flags.append("--gap-tail-shape")
            data = render(raw, folder/mode, singer, flags)
            for i, (key, vowel) in enumerate(cases):
                end = i*38400+20000
                assert data[end-1] == 0 and not any(data[end:end+1200])
                body = rms(data[end-480:end-240])
                tail = rms(data[end-240:end])
                rows.append([key, vowel, round(20*math.log10(tail/body), 3), *levels(data,i)])
        (root/singer/(mode+".json")).write_text(json.dumps(rows,ensure_ascii=False), "utf8")
        print(singer, mode, flush=True)

def compare(root):
    totals = {}
    pairs = {}
    for mode in ("before", "after"):
        a,b = [json.loads((root/s/(mode+".json")).read_bytes()) for s in SINGERS]
        diffs = [abs(x[2]-y[2]) for x,y in zip(a,b,strict=True) if x[0]>=69]
        assert len(diffs) == 24
        pairs[mode] = [round(d, 3) for d in diffs]
        totals[mode] = sum(diffs)/len(diffs)
        print(mode, "mean and max between singers (dB)", totals[mode], max(diffs))
    assert totals["after"] < totals["before"]
    # Guard individual regressions, including MIDI 72 /e/ and /o/.
    assert all(y <= x + .001 for x,y in zip(pairs["before"],pairs["after"],strict=True))
    for singer in SINGERS:
        changed = 0
        drift = []
        for group in (0,1):
            folder = root/singer/str(group)
            before,after = [samples(folder/mode) for mode in ("before","after")]
            jobs = [json.loads((folder/mode/"0.request.json").read_bytes()) for mode in ("before","after")]
            assert jobs[0]["capabilities"]["engineId"] != jobs[1]["capabilities"]["engineId"]
            for key in ("notes","phonemes","pitchCurves","pcm"):
                assert jobs[0][key] == jobs[1][key]
            previous = 0
            for i,(key,_) in enumerate(CASES[group*18:(group+1)*18]):
                end = i*38400+20000
                assert before[previous:end-480] == after[previous:end-480]
                x,y = before[end-480:end], after[end-480:end]
                assert x[-1] == y[-1] == 0
                assert not any(after[end:end+1200])
                if key < 69:
                    assert x == y
                if x != y:
                    changed += 1
                drift.append(abs(20*math.log10(rms(y)/rms(x))))
                previous = end
            assert before[previous:] == after[previous:]
            if group == 1:
                for mode,data in (("before",before),("after",after)):
                    # Keep the full rhythmic context for the six MIDI 76 vowels.
                    row = data[12*38400:]
                    gain = 2400/rms(row)
                    out = [round(x*gain) for x in row]
                    with wave.open(str(root/f"{singer}-{mode}.wav"),"wb") as w:
                        w.setparams((1,2,48000,0,"NONE","NONE"))
                        w.writeframes(struct.pack(f"<{len(out)}h", *out))
        print(singer, "changed", changed, "max 10 ms drift (dB)", max(drift))
        assert changed and max(drift) < .01


def check(root):
    trial(root, "before")
    trial(root, "after")
    compare(root)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
