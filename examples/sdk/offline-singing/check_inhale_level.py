"""Host gain ride across a three-part Japanese/Spanish phrase boundary."""
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory

from check_chorus_inhale import ANCHORS, mix, synth, trio
from check_palatal_flow import compare, samples
from check_staggered_inhale import write_audio
from inhale_preview import MS, ensemble, smooth
from reuse import previous_by_voice


def ride(voices, depth):
    result = {}
    for key, (job, dry, state) in voices.items():
        origin = job["pcm"]["startFrame"]

        def apply(i, x):
            t = (origin+i)/MS
            weight = smooth((t-1900)/750)*smooth((4050-t)/500)
            return round(x*10**(-depth*weight/20))

        signal = [apply(i, x) for i, x in enumerate(samples(dry))]
        result[key] = job, struct.pack(f"<{len(signal)}h", *signal), state
    return result


def db(signal):
    return 10*math.log10(sum(x*x for x in signal)/len(signal)/32768**2)


def verify(voices, output):
    fixed = ensemble(voices, ANCHORS)
    normal = ensemble(voices, ANCHORS, follow_level=True)
    muted = {k: (j, bytes(len(d)), s) for k, (j, d, s) in voices.items()}
    assert all(not any(d) for d, _ in ensemble(muted, ANCHORS, follow_level=True).values())
    quiet = ride(voices, 18)
    assert ensemble(quiet, ANCHORS) == fixed
    adaptive = ensemble(quiet, ANCHORS, follow_level=True)
    assert adaptive == ensemble(dict(reversed(list(quiet.items()))), ANCHORS, follow_level=True)
    # Change only the lead after the gap. Its intake should respond
    # without altering either neighbouring singer's PCM.
    lead = "voice.lead"
    job, dry, state = voices[lead]
    cut = 2*(job["phonemes"][17]["startFrame"]-job["pcm"]["startFrame"])
    one = dict(voices)
    one[lead] = job, dry[:cut]+quiet[lead][1][cut:], state
    split = ensemble(one, ANCHORS, follow_level=True)
    assert adaptive[lead][1]["inhaleGain"] < split[lead][1]["inhaleGain"] < 1
    assert all(split[k] == normal[k] for k in voices if k != lead)
    report = {}
    for k, (data, span) in adaptive.items():
        original, old = fixed[k]
        assert normal[k][0] == original
        assert all(span[field] == v for field, v in old.items())
        origin = quiet[k][0]["pcm"]["startFrame"]
        a, b = span["startFrame"]-origin, span["endFrame"]-origin
        before, after = [db(samples(x)[a:b]) for x in (original, data)]
        mean = 10*math.log10(span["beforeRms"]*span["afterRms"])
        assert after < before and after <= mean-21.98
        assert abs(after-before-20*math.log10(span["inhaleGain"])) < .03
        report[k] = dict(span, meanVowelDbfs=mean, fixedDbfs=before, adaptiveDbfs=after)
        print(k, *(round(x, 2) for x in (mean, before, after)))
    old, new = mix(quiet, fixed), mix(quiet, adaptive)
    assert len(new) == len(old) == 175560 and old != new
    for job, _, _ in voices.values():
        for p in job["phonemes"]:
            if p["symbol"] not in ("a", "i", "o"):
                a, b = p["startFrame"]-21600, p["endFrame"]-21600
                assert old[a:b] == new[a:b]
    (output/"levels.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf8")
    write_audio(output/"quiet.wav", new)
    compare(output/"compare.wav", [old, new])
    # Identical +12 dB monitoring gain on both sides, including silence.
    focus = [[4*x for x in s[105600:151200]] for s in (old, new)]
    assert max(abs(x) for s in focus for x in s) < 32767
    write_audio(output/"focus.wav", focus[0]+[0]*24000+focus[1])


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"chorus.ostf").write_bytes(trio())
    with TemporaryDirectory() as temp:
        folder = Path(temp)/"render"
        synth(trio(), folder)
        verify(previous_by_voice(folder), output)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
