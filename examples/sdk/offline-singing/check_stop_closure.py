"""Check the approach to pre-note stops in the Japanese/French duet."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_mi_arrival import matched, previous, PROFILES, read_stem, render, samples, suffix
from wind_song import encode, run, supported_lead, wind


def prepare(args):
    root, label, before, after, source = args
    names = ["extended", "compact-wide"]
    if label.endswith("swap"):
        names.reverse()
    flags = ["--phrase-v5", *(before if label.startswith("old") else after)]
    lead, other = [supported_lead(name)+flags for name in names]
    if label in ("partial", "fresh"):
        song = json.loads(source)
        song["tracks"][0]["clips"][0]["notes"][12]["pitch"] += 1
        source = encode(song)
    reuse = root/"new" if label == "partial" else None
    rows = run(source, root/label, other, routes={"voice.lead": lead}, strict=True, mix=True, reuse=reuse)
    assert [r["mode"] for r in rows] == (["partial", "reused"] if reuse else ["full", "full"])


def generate(root, before=(), after=("--stop-closure",)):
    root.mkdir(parents=True)
    (root/"wind.ostf").write_bytes(wind())
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("new", "new-swap", "fresh", "old", "old-swap")
        list(pool.map(prepare, [(root, label, before, after, wind()) for label in labels]))
    prepare((root, "partial", before, after, wind()))


def drop(x, end):
    def power(ms):
        start = end-ms*48
        return sum(v*v for v in x[start:start+384])
    return 10*math.log10(power(24)/power(12))


def verify(root):
    metrics = {}
    for swap, names in [("", ("extended", "compact-wide")), ("-swap", ("compact-wide", "extended"))]:
        folders = [root/(label+swap) for label in ("old", "new")]
        mixes = [read_stem(folder/"mix.wav") for folder in folders]
        matched(root/f"wind{swap}-ab.wav", mixes)
        clips = [[], []]
        for voice, name in enumerate(names):
            old, raw, points = previous(folders[0], voice)
            job, pcm, states = previous(folders[1], voice)
            caps = job["capabilities"]
            assert caps["stopClosure"] and caps["engineId"] != old["capabilities"]["engineId"]
            assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
            assert points == states and not job["unsupported"]
            origin = job["pcm"]["startFrame"]
            assert origin == 21600 and len(raw) == len(pcm) == 2*211680
            a, b = samples(raw), samples(pcm)
            cursor = 0
            for k, frame, lead in [(6, 45600, 2400), (15, 107520, 2880), (21, 150720, 2880)]:
                phone = job["phonemes"][k]
                assert phone["symbol"] == "t" and states[k]["frame"] == frame == phone["startFrame"]
                assert phone["endFrame"] == frame+lead
                edge = frame-origin
                assert a[cursor:edge-1152] == b[cursor:edge-1152]
                assert all(abs(y) <= abs(x) and x*y >= 0 for x, y in zip(
                    a[edge-1152:edge], b[edge-1152:edge], strict=True))
                cursor = edge
                before, after = drop(a, edge), drop(b, edge)
                assert before < after < 5
                metrics[f"{name}-{voice}-{k}"] = [round(before, 3), round(after, 3)]
                if voice == 0:
                    for clip, mix in zip(clips, mixes, strict=True):
                        clip.extend(mix[edge-3600:edge+7200])
                        clip.extend([0]*4800)
            assert a[cursor:] == b[cursor:]
            # Engine-only probes, not a transcription of the source lyrics.
            for symbol in ("p", "k"):
                part = suffix(job, states[5], 5)
                part["phonemes"] = part["phonemes"][:3]
                part["phonemes"][1] = dict(part["phonemes"][1], symbol=symbol)
                start = part["pcm"]["startFrame"]
                part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-start
                probe = render(part, caps, PROFILES[name])
                assert base64.b64decode(probe["audio"])[:7200] == pcm[2*(start-origin):2*(45600-origin)]
            reply = render(suffix(job, states[20], 20), caps, PROFILES[name])
            assert reply["checkpoints"] == states[20:]
            assert base64.b64decode(reply["audio"]) == pcm[2*(states[20]["frame"]-origin):]
        matched(root/f"stops{swap}-ab.wav", clips)
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    (root/"closure.json").write_bytes(encode(metrics))
    print(metrics)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(root)
    verify(root)
