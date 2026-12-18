"""Measure changing vibrato on a single vowel held across tempo and note changes."""
import base64
import json
from pathlib import Path
import sys

from check_high_join import score
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_vibrato_join import BASE, CONNECTED, single
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

EVOLVE = CONNECTED + ["--evolving-vibrato"]


def prepare(root):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    for label, data in (("split", score()), ("single", single()), ("move", score((79, 79, 77)))):
        (root / f"{label}.ostf").write_bytes(data)
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        for label, src, flags, prior in (("base", "split", CONNECTED, None),
                                         ("vary", "split", EVOLVE, "base"),
                                         ("single", "single", EVOLVE, None),
                                         ("partial", "move", EVOLVE, "vary"),
                                         ("fresh", "move", EVOLVE, None)):
            reports = run((root / f"{src}.ostf").read_bytes(), root / f"{name}-{label}",
                          EXTENDED+BASE, routes={"voice.lead": cmd+flags}, strict=True, mix=True,
                          ipa_choices=None if src == "single" else mapping,
                          reuse=root / f"{name}-{prior}" if prior else None)
            print(name, label, [r["mode"] for r in reports], flush=True)


def contour(x, start):
    # 25 pitch estimates per quarter second, starting at 500 ms.
    bands = [pitch_cents(x, start+j*12000, 79) for j in range(8)]
    values = [v for band in bands for v in band]
    return dict(spans=[max(b)-min(b) for b in bands], mean=sum(values)/len(values),
                peak=max(map(abs, values)), cents=values)


def verify(root):
    result = {}
    for name in ("extended", "compact"):
        base, vary, one, partial, fresh = [root / f"{name}-{label}" for label in
                                           ("base", "vary", "single", "partial", "fresh")]
        job, pcm, states = previous(vary, 0)
        old, raw, _ = previous(base, 0)
        assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        assert previous(one, 0)[1] == pcm and previous(base, 1)[1] == previous(vary, 1)[1]
        assert previous(partial, 0) == previous(fresh, 0)
        assert (partial / "mix.wav").read_bytes() == (fresh / "mix.wav").read_bytes()
        for folder, expected in ((vary, "full"), (partial, "partial")):
            assert json.loads((folder / "0.report.json").read_bytes())["mode"] == expected
        origin = job["pcm"]["startFrame"]
        start = job["phonemes"][1]["startFrame"]-origin
        assert raw[:2*(start+12480)] == pcm[:2*(start+12480)]
        for k in (2, 3):
            req = suffix(job, states[k], k)
            reply = render(req, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-origin):]
            assert reply["checkpoints"] == states[k:]
        pair = [samples(buf) for buf in (raw, pcm)]
        compare(root / f"{name}.wav", pair)
        a, b = [contour(x, start) for x in pair]
        print(name, a["spans"], b["spans"], b["mean"], b["peak"], flush=True)
        assert max(a["spans"])-min(a["spans"]) < 1.
        assert b["spans"][0] < 35 and max(b["spans"]) > 45
        assert abs(b["mean"]) < 1 and b["peak"] < 28
        assert max(abs(y-x) for x, y in zip(b["cents"], b["cents"][1:])) < 11
        # Every note has an explicit curve. Automatic pitch must stay silent.
        curves = [dict(id=f"curve-{i}", targetNoteId=n["id"], interpolation="step",
                       points=[dict(frame=n["startFrame"], value=15)])
                  for i, n in enumerate(job["notes"])]
        fixed = dict(job, pitchCurves=curves)
        replies = [render(fixed, caps, PROFILES[name]) for caps in
                   (old["capabilities"], job["capabilities"])]
        assert replies[0]["audio"] == replies[1]["audio"]
        assert replies[0]["checkpoints"] == replies[1]["checkpoints"]
        result[name] = dict(base=a, vary=b)
    (root / "contours.json").write_bytes(encode(result))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    verify(root)
