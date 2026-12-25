"""Check consonant timing, attack energy and vowel color on gated linear bends."""
from pathlib import Path
import sys
from check_curved_core import FLAGS, MS, cast, negotiate, difference, edge, pair, rms, synth
import math, statistics, json


def onset(phone, lead, text, midi, ms, depth):
    job = pair(text, midi, ms, depth)
    job["phonemes"].insert(0, dict(job["phonemes"][0], id="pre", symbol=phone,
                                   startFrame=-lead*MS, endFrame=0))
    job["pcm"].update(startFrame=-lead*MS, frameCount=(lead+2*ms)*MS)
    return job


def config(mode):
    command = cast("extended")["default"] + FLAGS + [
        "--curved-vowel-level", "--nasal-m", "--nasal-n"]
    if mode != "dry":
        command.append("--curved-vowel-core")
    if mode == "protected":
        command.append("--keep-vowel-attack")
    return negotiate.exchange(command, dict(protocol=negotiate._VERSION, operation="capabilities"))


def measure():
    dry, core, wet = map(config, ("dry", "core", "protected"))
    assert wet["keepVowelAttack"] and core["engineId"] != wet["engineId"]
    rows = []
    for phone in "smn":
        for midi in (60, 69, 76):
            for text in ("ai", "ie", "eo", "oɯ", "ɯa"):
                for ms, depth in ((20, -50), (32, 50), (48, -50)):
                    lead = 40
                    k, n = lead*MS, ms*MS
                    j = onset(phone, lead, text, midi, ms, depth)
                    x, old = synth(j, dry)
                    before, _ = synth(j, core)
                    y, states = synth(j, wet)
                    ref, _ = synth(onset(phone, lead, text[0]*2, midi, ms, depth), dry)
                    assert x[:k] == y[:k] and rms(y[:k]) > 0 and x[k+n:] == y[k+n:]
                    assert old == states and [s["frame"] for s in states] == [-k, 0, n]
                    for i, start in ((1, 0), (2, n)):
                        shape = dict(j["pcm"], startFrame=start, frameCount=2*n-start)
                        z, rs = synth(dict(j, pcm=shape, phonemes=j["phonemes"][i:],
                                           resume=states[i]), wet)
                        assert z == y[k+start:] and rs == states[i:]
                    delta = max(abs(a-b) for a,b in zip(x[k:k+6*MS], y[k:k+6*MS]))
                    rows.append(dict(delta=delta, prior=edge(before,k)-edge(x,k), phone=phone, midi=midi, text=text, ms=ms, depth=depth,
                                     dry=difference(x[k:], n, midi, ref[k:]),
                                     wet=difference(y[k:], n, midi, ref[k:]),
                                     attack=edge(y,k)-edge(x,k), peak=max(map(abs,y)),
                                     level=20*math.log10(rms(y[k:k+n])/rms(x[k:k+n]))))
    return rows

def examples(root):
    import struct
    import wave
    for mode in ("dry", "core", "protected"):
        config_for_mode = config(mode)
        samples = []
        for phone in "smn":
            for text in ("ai", "ie", "eo", "oɯ", "ɯa"):
                audio, _ = synth(onset(phone, 40, text, 69, 32, 50), config_for_mode)
                samples.extend(audio)
                samples.extend([0]*(96*MS))
        gain = 1800/rms(samples)
        matched = [round(a*gain) for a in samples]
        assert max(map(abs, matched)) < 32767
        with wave.open(str(root/(mode+".wav")), "wb") as out:
            out.setparams((1, 2, 48000, 0, "NONE", ""))
            out.writeframes(struct.pack(f"<{len(matched)}h", *matched))
        print(mode, len(matched), rms(matched), max(map(abs, matched)))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    examples(root)
    rows = measure()
    assert len(rows) == 135
    assert all(r["wet"] < r["dry"] and r["delta"] <= 1 and abs(r["attack"]) < .0002
               and abs(r["level"]) < 1 and r["peak"] < 32767 for r in rows)
    (root/"attack.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), "utf8")
    print("135 onsets, 270 resumes PASS", statistics.median(r["wet"] for r in rows))
