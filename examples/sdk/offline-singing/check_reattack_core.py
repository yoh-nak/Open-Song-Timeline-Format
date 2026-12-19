"""Reserve a stable pitch in the short middle of two consecutive slides."""
import base64
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_brief_reattack import brief
from check_close_reattack import FLAGS, MARK
from check_high_join import level
from check_join import rms
from math import log10, log2
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import run
from reuse import previous


def chain(final=75):
    song = json.loads(brief())
    lyrics = song["lyrics"]
    lyrics["phrases"][0]["text"] = lyrics["phrases"][0]["text"].replace("est", "y")
    lyrics["units"][-1].update(text="y", pronunciation="i", phonetics=[
        dict(alphabet="ipa", language="fr", symbols=["i"])])
    for track in song["tracks"]:
        clip = track["clips"][0]
        clip["vocalPerformances"][0]["phonemeEvents"][-1]["symbol"] = "i"
    lead = song["tracks"][0]["clips"][0]
    lead["notes"][-1].update(pitch=final, duration=84)
    lead["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] = 84
    return encode(song)


def check_colour(job, profile, data, states, mid, output):
    # Renderer control with the previous 30 ms tract transition. Keep the
    # pitch treatment identical so only vowel colour and level can change.
    caps = job["capabilities"]
    assert caps["reattackVowelCore"]
    previous_caps = dict(caps, reattackVowelCore=False)
    part = suffix(job, states[5], 5)
    start = mid-1500
    prior = data[:2*start]+base64.b64decode(render(part, previous_caps, profile)["audio"])
    if profile == COMPACT:
        assert prior == data
        return
    # The earlier support ramp starts one sample before the oral transition.
    original_start = mid+1500-1440-1
    assert prior[:2*original_start] == data[:2*original_start]
    pair = samples(prior), samples(data)
    for i, x in enumerate(pair):
        ratios, levels = [], []
        for t in (-8, -4, 0, 4, 8):
            center = mid+48*t
            pitch = max(range(6700, 6901, 5), key=lambda p: level(x, center, p/100))
            assert abs(pitch-6800) <= 10
            h4 = level(x, center, pitch/100+24)
            h6 = level(x, center, pitch/100+12*log2(6))
            ratios.append(h4-h6)
            levels.append(20*log10(rms(x[center-240:center+240])/32768))
        colour_range = max(ratios)-min(ratios)
        level_range = max(levels)-min(levels)
        print("H4/H6 range, RMS range", colour_range, level_range, flush=True)
        if i:
            assert colour_range < 1 and level_range < .6
        else:
            assert colour_range > 3 and level_range > .8
    compare(output/"colour.wav", [x[mid-14400:mid+14400] for x in pair])


def verify(root, singer, output):
    name, profile = ("compact", COMPACT) if singer == SMALL else ("extended", EXTENDED)

    def save(label, prior=None):
        cmd = singer+FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4"]
        if label != "old":
            cmd.append("--reattack-core")
        policy = mapping(cmd)[1] if singer == SMALL else None
        reports = run(chain(74 if label in ("edit", "fresh") else 75), root/label, FULL+FLAGS,
                      routes={"voice.lead": cmd}, ipa_map=policy, strict=True, mix=True,
                      reuse=root/prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(name, label, modes, flush=True)
        return modes

    save("old")
    assert save("new", "old") == ["full", "reused"]
    job, data, states = previous(root/"new", 0)
    baseline, dry, _ = previous(root/"old", 0)
    for field in ("pcm", "units", "notes", "phonemes", "tempos", "pitchCurves"):
        assert baseline[field] == job[field]
    assert previous(root/"old", 1)[1] == previous(root/"new", 1)[1]
    assert [s["frame"] for s in states[4:7]] == [108000, 111600, 114600]
    assert [p["symbol"] for p in job["phonemes"][4:]] == ["i", "i" if singer == SMALL else "y", "i"]
    origin = job["pcm"]["startFrame"]
    mid = 113100-origin
    assert data[:2*(mid-1500)] == dry[:2*(mid-1500)] and len(data) == len(dry)
    check_colour(job, profile, data, states, mid, output)
    pair = samples(dry), samples(data)
    for index, x in enumerate(pair):
        pitches = [max(range(6700, 7501, 5), key=lambda p: level(x, mid+48*t, p/100))
                   for t in (-30, -18, -10, -6, 0, 6, 10, 18, 30)]
        print(name, pitches, flush=True)
        error = max(abs(p-6800) for p in pitches[2:7])
        assert error <= 10 if index else error >= 50
        assert min(pitches[0], pitches[-1]) >= 7080
    compare(output/(name+".wav"), [x[mid-14400:mid+14400] for x in pair])
    for i in (5, 6):
        part = suffix(job, states[i], i)
        tail = render(part, job["capabilities"], profile)
        start = states[i]["frame"]-origin
        assert base64.b64decode(tail["audio"]) == data[2*start:]
        assert tail["checkpoints"] == states[i:]
    assert save("edit", "new") == ["partial", "reused"]
    save("fresh")
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"edit/mix.wav").read_bytes() != (root/"new/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    (output/"chain.ostf").write_bytes(chain())
    for singer in (FULL, SMALL):
        with TemporaryDirectory() as temp:
            verify(Path(temp), singer, output)
