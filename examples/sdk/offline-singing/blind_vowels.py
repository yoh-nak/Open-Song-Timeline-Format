"""Generate anonymized high-vowel clips, a separate key and PCM measurements."""
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
import secrets
import struct
import sys
import wave

from blue_sky import score
from check_join import rms
from check_mixed_entries import frequency
from check_nasal_n import amplitude
from check_palatal_flow import samples
from negotiate import run
from reuse import previous
from wind_song import encode, singer

VOWELS = "aiɯeou"
PROFILES = ("extended", "compact-wide")
RATE = 48000


def stimulus(high):
    song = json.loads(score())
    lyrics = song["lyrics"]
    song["song"]["title"] = "Vowels "+str(high)
    song["timeline"]["tempoChanges"] = [dict(at=0, bpm=120)]
    lyrics["phrases"][0]["text"] = "ああいいううええおおou ou"
    lyrics["units"] = lyrics["units"][:12]
    ids = [u["id"] for u in lyrics["units"]]
    lyrics["alignments"] = [a for a in lyrics["alignments"] if a["unitIds"][0] in ids]
    for j, unit in enumerate(lyrics["units"]):
        text, reading = ("あ", "い", "う", "え", "お", "ou")[j//2], ("ア", "イ", "ウ", "エ", "オ", "ou")[j//2]
        unit.update(text=text, pronunciation=reading, phonetics=[
            dict(alphabet="ipa", language="fr" if j >= 10 else "ja", symbols=[VOWELS[j//2]])])
    for track in song["tracks"]:
        clip = track["clips"][0]
        clip.update(duration=5760, notes=clip["notes"][:12])
        perf = clip["vocalPerformances"][0]
        perf.update(pitchCurves=[], phonemeEvents=[])
        for j, note in enumerate(clip["notes"]):
            at = 960*(j//2)+240*(j%2)
            length = 600 if j%2 else 240
            note.update(start=at, duration=length, pitch=high if j%2 else high-7)
            perf["phonemeEvents"].append(dict(id=note["id"]+".v", unitId=ids[j], noteId=note["id"],
                alphabet="ipa", symbol=VOWELS[j//2], start=at, duration=length))
    return encode(song)


def command(profile, part, mode):
    cmd = singer(profile)
    for j in range(0, 12, 2):
        cmd += ["--carry-vowel", f"{part}.n{j}.v", f"{part}.n{j+1}.v"]
    if mode != "original":
        cmd.append("--carry-resonance")
    if mode == "detail":
        cmd.append("--carry-detail")
    return cmd


def harmonic_vector(x, hz):
    # The same 80 ms Hann window and six harmonics for both pitches.
    v = [amplitude(x[2400:6240], k*hz) for k in range(1, 7)]
    return [a/math.hypot(*v) for a in v]


def distances(vectors):
    return {a+"-"+b: math.dist(vectors[a], vectors[b]) for a, b in itertools.combinations(VOWELS, 2)}


def write_pack(folder, items, seed):
    folder.mkdir()
    order = list(items)
    random.Random(seed).shuffle(order)
    target = min(rms(x) for x in items.values())
    answers, key = [], []
    with wave.open(str(folder / "listen.wav"), "wb") as reel:
        reel.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        for n, label in enumerate(order, 1):
            x = items[label]
            scale = target/rms(x)
            y = [round(v*scale) for v in x]
            assert abs(rms(y)-target) < 1 and max(map(abs, y)) < 32767
            pcm = struct.pack(f"<{len(y)}h", *y)
            name = f"{n:02}.wav"
            with wave.open(str(folder / name), "wb") as stream:
                stream.setparams((1, 2, RATE, 0, "NONE", "NONE"))
                stream.writeframes(pcm)
            reel.writeframes(pcm+bytes(2*(RATE-len(y))))
            answers.append(dict(file=name, heard=None, naturalness=None))
            high, mode, vowel = label
            key.append(dict(file=name, midi=high, mode=mode, ipa=vowel,
                            pcmSha256=hashlib.sha256(pcm).hexdigest()))
    (folder / "responses.json").write_bytes(encode(answers))
    return dict(seed=seed, rms=target, trials=key)


def generate(root, seed=None):
    if seed is None:
        seed = secrets.randbits(63)
    items = {p: {} for p in PROFILES}
    metrics = {}
    for high in (72, 79):
        data = stimulus(high)
        (root / f"vowels-{high}.ostf").write_bytes(data)
        hz = 440*2**((high-69)/12)
        for mode in ("original", "tuned", "detail"):
            dest = root / f"{high}-{mode}"
            run(data, dest, command(PROFILES[1], "lower", mode),
                routes={"voice.lead": command(PROFILES[0], "lead", mode)}, strict=True, mix=True)
            for i, profile in enumerate(PROFILES):
                job, raw, _ = previous(dest, i)
                x = samples(raw)
                vectors, errors = {}, []
                for j, vowel in enumerate(VOWELS):
                    event = job["phonemes"][2*j+1]
                    assert event["symbol"] == vowel and event["startFrame"] == 30000+24000*j
                    start = event["startFrame"]-job["pcm"]["startFrame"]+1440
                    clip = x[start:start+11520]
                    assert len(clip) == 11520 and max(map(abs, clip)) < 32767
                    errors.append(abs(frequency(clip, 2400, hz)-hz))
                    vectors[vowel] = harmonic_vector(clip, hz)
                    # Apply identical 10 ms raised cosine edges before RMS matching.
                    items[profile][high, mode, vowel] = [
                        v*(.5-.5*math.cos(math.pi*min(k, len(clip)-1-k, 480)/480))
                        for k, v in enumerate(clip)]
                pairs = distances(vectors)
                closest = min(pairs, key=pairs.get)
                metrics[f"{profile}/{high}/{mode}"] = dict(distance=pairs, maxErrorHz=max(errors))
                print(profile, high, mode, ascii(closest), round(pairs[closest], 4),
                      round(pairs["ɯ-u"], 4), round(max(errors), 3), flush=True)
    keys = {p: write_pack(root / f"set-{i+1}", items[p], seed+i) for i, p in enumerate(PROFILES)}
    (root / "key.json").write_bytes(encode(keys))
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    generate(folder, int(sys.argv[2]) if len(sys.argv) > 2 else None)
