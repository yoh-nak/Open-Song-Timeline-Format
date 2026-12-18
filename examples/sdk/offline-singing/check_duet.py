"""Verify two independent held vowels, displaced entrances and unequal engine tails."""
import json
from pathlib import Path
import struct
import sys
import tempfile
import wave

from check_mapping import EXTENDED, refuse
from negotiate import _mix_pcm, _mix_plan, run
from reuse import previous

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "held-duet.ostf").read_bytes()
POLICY = (HERE / "duet.json").read_bytes()
HOLDS = [("voice.lead", "sustain"), ("voice.lower", "a.lower")]
ROUTES = {"voice.lower": ["node", str(HERE / "harmonic.mjs")]}


def verify(root):
    def render(name, data=SOURCE, **options):
        return run(data, root / name, EXTENDED, routes=ROUTES, strict=True, ipa_choices=POLICY,
                   holds=HOLDS, mix=True, **options)

    plan = render("dry", inspect_only=True)
    assert not (root / "dry").exists()
    folder = root / "mixed"
    reports = render("mixed")
    manifest = json.loads((folder / "mix.json").read_bytes())
    shape = dict(startFrame=21000, frameCount=135960, rateHz=48000, channels=1, format="s16le")
    assert manifest["pcm"] == shape and manifest["bodyFrameCount"] == 135000
    assert all(p["mixPcm"] == shape for p in plan)
    assert [s["frameCount"] for s in manifest["stems"]] == [135480, 135960]
    assert [s["timing"]["latencyFrames"] for s in manifest["stems"]] == [0, 256]
    jobs = []
    for i, (expected, symbol) in enumerate([([24000, 60000, 108000, 156000], "ɑ"),
                                            ([30000, 84000, 156000], "a")]):
        job, pcm, _ = previous(folder, i)
        jobs.append((job, reports[i], pcm))
        assert reports[i]["holdExpansions"][0]["frames"] == expected
        parts = [d for d in reports[i]["ipaDecisions"] if d.get("sourceEventId")]
        assert [p["requested"] for p in parts] == [symbol] * (len(expected) - 1)
        assert [p["startFrame"] for p in parts] + [parts[-1]["endFrame"]] == expected
        assert manifest["stems"][i]["requestId"] == job["requestId"]
        assert manifest["sourceSha256"] == job["sourceSha256"]
    with wave.open(str(folder / "mix.wav"), "rb") as wav:
        assert wav.getparams()[:4] == (1, 2, 48000, 135960)
        mixed = struct.unpack("<135960h", wav.readframes(135960))
    lead = struct.unpack("<135480h", jobs[0][2])
    lower = struct.unpack("<135960h", jobs[1][2])
    assert any(lead[:3000]) and not any(lower[:9000]) and lower[9000] != 0
    assert any(mixed[135480:]) and all(
        value == ((lead[i] if i < len(lead) else 0) + lower[i]) // 2
        for i, value in enumerate(mixed))
    print("first lower frame", 21000 + next(i for i, x in enumerate(lower) if x),
          "mixed frames", len(mixed), "last 480 peak", max(map(abs, mixed[-480:])))

    # The host must not pair different body clocks, truncated buffers or swapped requests.
    a, b = [j[0] for j in jobs]
    refuse(_mix_plan, [(None, a), (None, dict(b, pcm=dict(b["pcm"], startFrame=21001)))])
    refuse(_mix_pcm, manifest, list(reversed(jobs)))
    refuse(_mix_pcm, manifest, [jobs[0], (b, reports[1], jobs[1][2][:-2])])

    # Explicit note-local IPA, independently of the hold projection and choice policy.
    split = json.loads(SOURCE)
    for track, symbol in zip(split["tracks"], ("ɑ", "a")):
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        vowel = events.pop()
        for note in clip["notes"]:
            events.append(dict(vowel, id="manual." + note["id"], noteId=note["id"],
                               start=note["start"], duration=note["duration"], symbol=symbol))
    run(json.dumps(split).encode(), root / "manual", EXTENDED, routes=ROUTES, strict=True, mix=True)
    for filename in ("0.wav", "1.wav", "mix.wav"):
        assert (root / "manual" / filename).read_bytes() == (folder / filename).read_bytes()

    changed = json.loads(SOURCE)
    changed["tracks"][1]["clips"][0]["notes"][1]["pitch"] = 53
    data = json.dumps(changed).encode()
    edits = render("edited", data, reuse=folder)
    render("fresh", data)
    assert [r["mode"] for r in edits] == ["reused", "partial"]
    assert (root / "edited/mix.wav").read_bytes() != (folder / "mix.wav").read_bytes()
    assert (root / "edited/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("manual stems and mix identical, lower edit", edits[1]["replacedFrames"], "lead reused")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
